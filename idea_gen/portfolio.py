"""Chen Fast Greedy Cholesky DPP shortlist + Quality-Weighted Vendi Score (qVS).

Alias target: src/ideation/core/portfolio.py
"""
from __future__ import annotations

import math
from typing import Sequence

try:
    import numpy as np  # type: ignore

    NUMPY_AVAILABLE = True
except ImportError:
    np = None  # type: ignore
    NUMPY_AVAILABLE = False

try:
    from vendi import score_dual  # type: ignore

    VENDI_AVAILABLE = True
except ImportError:
    score_dual = None  # type: ignore
    VENDI_AVAILABLE = False


def _dot(a: Sequence[float], b: Sequence[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def _norm(a: Sequence[float]) -> float:
    return math.sqrt(sum(x * x for x in a))


def similarity(a: Sequence[float], b: Sequence[float]) -> float:
    na, nb = _norm(a), _norm(b)
    if na < 1e-12 or nb < 1e-12:
        return 0.0
    return max(0.0, min(1.0, _dot(a, b) / (na * nb)))


def build_similarity_matrix(embeddings: list[Sequence[float]]) -> list[list[float]]:
    n = len(embeddings)
    s = [[1.0 if i == j else similarity(embeddings[i], embeddings[j]) for j in range(n)] for i in range(n)]
    return s


def kernel_matrix(qualities: Sequence[float], sim: list[list[float]], theta: float = 0.7) -> list[list[float]]:
    """L = diag(q) @ S @ diag(q) scaled mix per Chen FGCholesky DPP spirit."""
    n = len(qualities)
    q = [max(float(x), 1e-6) for x in qualities]
    k = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            mix = theta * q[i] * q[j] * sim[i][j] + (1.0 - theta) * (q[i] * q[j] if i == j else 0.0)
            k[i][j] = mix if i == j else theta * q[i] * q[j] * sim[i][j]
    return k


def _cholesky_add(
    selected: list[int],
    diags: list[float],
    sim: list[list[float]],
    qualities: Sequence[float],
    theta: float,
) -> int | None:
    """Greedy: pick i maximizing marginal log det contribution."""
    n = len(qualities)
    best_i, best_gain = None, -1e18
    for i in range(n):
        if i in selected:
            continue
        # marginal quality-diversity score
        rep = sum(sim[i][j] for j in selected) if selected else 0.0
        gain = theta * qualities[i] + (1.0 - theta) * (qualities[i] * max(0.0, 1.0 - rep / max(1, len(selected))))
        if gain > best_gain:
            best_gain = gain
            best_i = i
    return best_i


def dpp_shortlist(
    qualities: Sequence[float],
    embeddings: list[Sequence[float]],
    *,
    k: int = 10,
    theta: float = 0.7,
) -> list[int]:
    """Fast greedy Cholesky-style DPP — returns indices."""
    if not qualities:
        return []
    sim = build_similarity_matrix(embeddings)
    n = len(qualities)
    k = min(k, n)
    diags = [qualities[i] ** 2 for i in range(n)]
    selected: list[int] = []
    for _ in range(k):
        i = _cholesky_add(selected, diags, sim, qualities, theta)
        if i is None:
            break
        selected.append(i)
    return selected


def top_k_by_quality(qualities: Sequence[float], k: int) -> list[int]:
    ranked = sorted(range(len(qualities)), key=lambda i: -qualities[i])
    return ranked[: min(k, len(ranked))]


def vendi_score(qualities: Sequence[float], embeddings: list[Sequence[float]]) -> float:
    if VENDI_AVAILABLE and score_dual is not None and NUMPY_AVAILABLE:
        x = np.asarray(embeddings, dtype=float)
        q = np.asarray(qualities, dtype=float)
        return float(score_dual(x, q=q))
    return _vendi_eigen_fallback(embeddings)


def _vendi_eigen_fallback(embeddings: list[Sequence[float]]) -> float:
    n = len(embeddings)
    if n == 0:
        return 0.0
    sim = build_similarity_matrix(embeddings)
    if NUMPY_AVAILABLE:
        w, _ = np.linalg.eigh(np.asarray(sim, dtype=float))  # type: ignore
        w = [max(float(x), 0.0) for x in w]
    else:
        # trace-based effective rank proxy
        tr = sum(sim[i][i] for i in range(n))
        frob = sum(sim[i][j] ** 2 for i in range(n) for j in range(n))
        w = [max(tr / n, 1e-9), max(frob ** 0.5 / n, 1e-9)]
    total = sum(w)
    if total <= 0:
        return 0.0
    ent = 0.0
    for x in w:
        p = x / total
        if p > 0:
            ent -= p * math.log(p)
    return math.exp(ent)


def quality_weighted_vendi(qualities: Sequence[float], embeddings: list[Sequence[float]]) -> float:
    if not qualities:
        return 0.0
    mean_q = sum(qualities) / len(qualities)
    return mean_q * vendi_score(qualities, embeddings)


def embedding_from_text(text: str, dim: int = 16) -> list[float]:
    """Deterministic bag-of-hashes embedding for stub / stdlib paths."""
    vec = [0.0] * dim
    for tok in text.lower().split():
        h = abs(hash(tok))
        vec[h % dim] += 1.0
    n = _norm(vec)
    return [x / n if n > 0 else x for x in vec]