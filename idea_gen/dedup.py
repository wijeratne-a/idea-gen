"""Dedup memory: exact, near-duplicate, TF-IDF cosine, killed-list block.

The 0.95 cosine threshold in config is defined on embeddings. No embedding
model is bundled, so the local default scores TF-IDF cosine over candidate
text and applies the same threshold — a conservative stand-in. Plug a real
embedder in by passing `embedder=` (callable text -> list[float]) to
DedupMemory; the threshold semantics stay identical.
"""
from __future__ import annotations

import json
import math
import os
import re
from collections import Counter

STOP = set("a an the of for to in on and or is are was were be by with from at as it its this that these those who what when where which".split())


def normalize(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def tokens(text: str) -> set[str]:
    return {t for t in normalize(text).split() if t not in STOP and len(t) > 2}


def jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def tfidf_cosine(a: str, b: str) -> float:
    ca, cb = Counter(normalize(a).split()), Counter(normalize(b).split())
    vocab = set(ca) | set(cb)
    if not vocab:
        return 0.0
    # idf over a 2-doc corpus: rare shared terms count more
    def vec(c):
        v = {}
        for t in vocab:
            df = (t in ca) + (t in cb)
            idf = math.log(2 / df) + 1.0 if df else 1.0
            v[t] = c.get(t, 0) * idf
        return v
    va, vb = vec(ca), vec(cb)
    dot = sum(va[t] * vb[t] for t in vocab)
    na = math.sqrt(sum(x * x for x in va.values()))
    nb = math.sqrt(sum(x * x for x in vb.values()))
    return dot / (na * nb) if na and nb else 0.0


class KilledList:
    """Blocklist loaded from data/killed.json (STATE.md + LOOP_BRIEF + MEMORY)."""

    def __init__(self, path: str):
        data = json.load(open(path, encoding="utf-8"))
        self.entries = data["entries"]
        self._token_sets = [(e, tokens(e["name"] + " " + e.get("kill_reason", "")))
                            for e in self.entries]

    def match(self, candidate_text: str, threshold: float = 0.55):
        """Return (entry, score) of best killed-list match, else (None, 0)."""
        ct = tokens(candidate_text)
        best, best_score = None, 0.0
        for entry, kt in self._token_sets:
            s = jaccard(ct, kt)
            # substring boost: candidate name contained in killed name or vice versa
            name = normalize(entry["name"])
            if normalize(candidate_text) and (name in normalize(candidate_text)
                                              or normalize(candidate_text)[:60] in name):
                s = max(s, 0.9)
            if s > best_score:
                best, best_score = entry, s
        if best_score >= threshold:
            return best, best_score
        return None, best_score


class DedupMemory:
    """Session/run dedup: exact + near-duplicate + cosine threshold."""

    def __init__(self, cosine_threshold: float = 0.95, jaccard_threshold: float = 0.70,
                 embedder=None):
        self.cosine_threshold = cosine_threshold
        self.jaccard_threshold = jaccard_threshold
        self.embedder = embedder
        self.seen: list[tuple[str, set[str]]] = []  # (text, token set)

    def _cosine(self, a: str, b: str) -> float:
        if self.embedder is not None:
            va, vb = self.embedder(a), self.embedder(b)
            dot = sum(x * y for x, y in zip(va, vb))
            na = math.sqrt(sum(x * x for x in va))
            nb = math.sqrt(sum(x * x for x in vb))
            return dot / (na * nb) if na and nb else 0.0
        return tfidf_cosine(a, b)

    def check(self, text: str):
        """Return (is_duplicate, reason, score)."""
        norm = normalize(text)
        toks = tokens(text)
        for seen_text, seen_toks in self.seen:
            if normalize(seen_text) == norm:
                return True, "exact duplicate", 1.0
            j = jaccard(toks, seen_toks)
            if j >= self.jaccard_threshold:
                return True, f"near-duplicate (jaccard {j:.2f})", j
            c = self._cosine(text, seen_text)
            if c >= self.cosine_threshold:
                return True, f"embedding/TF-IDF cosine {c:.2f} >= {self.cosine_threshold}", c
        return False, "", 0.0

    def add(self, text: str):
        self.seen.append((text, tokens(text)))
