"""Minimal YAML-subset config loader (stdlib only — no PyYAML dependency).

Supports the subset used by config.yaml: nested mappings by indentation,
lists of scalars, strings, ints, floats, booleans. Anything else raises.
"""
from __future__ import annotations

import os
import re

DEFAULTS = {
    "gates": {"tam_floor_usd": 3000000, "tam_floor_is_kill": True,
              "start_capital_test_usd": 5000, "start_capital_revenue_usd": 25000,
              "require_named_payer": True, "require_named_incumbent_check": True,
              "require_backtestable_validation": True},
    "killed_list_path": "data/killed.json",
    "dedup": {"embedding_cosine_threshold": 0.95, "near_duplicate_jaccard": 0.70,
              "killed_jaccard": 0.55},
    "map_elites": {"mechanism_axis": [], "payer_decision_axis": []},
    "sampler": {"sessions_default": 5, "temperature_tier1": 0.7,
                "temperature_tier2_min": 1.0, "temperature_tier2_max": 1.3,
                "vs_responses": 5, "vs_novelty_p": 0.10,
                "elo_rounds": 3, "elo_k": 32, "elo_start": 1500},
    "backends": {"default": "stub"},
    "verification": {"patent_rag": "not_configured", "unit_economics": "stub_model",
                     "prepay_test": "tracker_only"},
    "vector_store": {"backend": "sqlite_standin", "sqlite_path": "data/vector_store.sqlite"},
    "centroids": {"path": "data/centroids.json", "n_centroids": 150},
}


def _scalar(tok: str):
    tok = tok.strip()
    if tok in ("true", "True"):
        return True
    if tok in ("false", "False"):
        return False
    if re.fullmatch(r"-?\d+", tok):
        return int(tok)
    if re.fullmatch(r"-?\d+\.\d+", tok):
        return float(tok)
    if (tok.startswith('"') and tok.endswith('"')) or (tok.startswith("'") and tok.endswith("'")):
        return tok[1:-1]
    return tok


def parse_yaml_subset(text: str) -> dict:
    """Indent parser handling `key:` blocks and `- item` lists."""
    lines = []
    for raw in text.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        lines.append((len(raw) - len(raw.lstrip()), raw.strip()))
    root: dict = {}
    stack = [(-1, root)]
    i = 0
    while i < len(lines):
        indent, line = lines[i]
        while stack and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]
        if line.startswith("- "):
            if not isinstance(parent, list):
                raise ValueError(f"list item without list parent: {line!r}")
            parent.append(_scalar(line[2:]))
            i += 1
            continue
        if ":" not in line:
            raise ValueError(f"unparsable line: {line!r}")
        key, _, val = line.partition(":")
        key, val = key.strip(), val.strip()
        if val != "":
            if not isinstance(parent, dict):
                raise ValueError(f"key under list parent: {line!r}")
            parent[key] = _scalar(val)
            i += 1
            continue
        nxt = lines[i + 1] if i + 1 < len(lines) else (0, "")
        child = [] if (nxt[1].startswith("- ") and nxt[0] > indent) else {}
        if not isinstance(parent, dict):
            raise ValueError(f"nested block under list parent: {line!r}")
        parent[key] = child
        stack.append((indent, child))
        i += 1
    return root


def load_config(path: str | None = None) -> dict:
    """Load config.yaml; falls back to DEFAULTS when the file is absent."""
    cfg = {k: (dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v)
           for k, v in DEFAULTS.items()}
    if path is None:
        path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                            "config.yaml")
    if not os.path.exists(path):
        return cfg
    parsed = parse_yaml_subset(open(path, encoding="utf-8").read())
    for k, v in parsed.items():
        if isinstance(v, dict) and isinstance(cfg.get(k), dict):
            cfg[k].update(v)
        else:
            cfg[k] = v
    return cfg
