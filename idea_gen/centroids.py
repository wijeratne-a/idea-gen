"""STAND-IN CVT centroids via deterministic k-means on killed-list + stub TF-IDF.

These are NOT real patent/startup embeddings. Phase 2 replaces this with
pyribs / reference-corpus embeddings. Output: ``data/centroids.json``.
"""
from __future__ import annotations

import json
import math
import os
import random
from typing import Any

from idea_gen.dedup import KilledList, normalize

STAND_IN_SOURCE = "killed-list + stub TF-IDF embeddings"

_DIM = 64


def _hash_embed(text: str, dim: int = _DIM) -> list[float]:
    """Deterministic bag-of-words hash embedding (stdlib stand-in)."""
    vec = [0.0] * dim
    for tok in normalize(text).split():
        h = hash(tok) % dim
        vec[h] += 1.0
    norm = math.sqrt(sum(x * x for x in vec))
    return [x / norm for x in vec] if norm else vec


def _kmeans(
    points: list[list[float]],
    k: int,
    seed: int = 42,
    max_iters: int = 50,
) -> list[list[float]]:
    if not points:
        return []
    k = min(k, len(points))
    rng = random.Random(seed)
    centroids = [list(points[i]) for i in rng.sample(range(len(points)), k)]
    assignments = [0] * len(points)
    for _ in range(max_iters):
        changed = False
        for i, p in enumerate(points):
            best_j, best_d = 0, float("inf")
            for j, c in enumerate(centroids):
                d = sum((a - b) ** 2 for a, b in zip(p, c))
                if d < best_d:
                    best_d, best_j = d, j
            if assignments[i] != best_j:
                assignments[i] = best_j
                changed = True
        new_c: list[list[float]] = []
        for j in range(k):
            cluster = [points[i] for i, a in enumerate(assignments) if a == j]
            if not cluster:
                new_c.append(list(centroids[j]))
                continue
            dim = len(cluster[0])
            mean = [sum(pt[d] for pt in cluster) / len(cluster) for d in range(dim)]
            new_c.append(mean)
        centroids = new_c
        if not changed:
            break
    return centroids


def build_centroids(
    killed_path: str,
    n_centroids: int = 150,
    seed: int = 42,
) -> dict[str, Any]:
    kl = KilledList(killed_path)
    texts = [e["name"] + " " + e.get("kill_reason", "") for e in kl.entries]
    vectors = [_hash_embed(t) for t in texts]
    centroids = _kmeans(vectors, n_centroids, seed=seed)
    return {
        "stand_in": True,
        "source": STAND_IN_SOURCE,
        "n_centroids": len(centroids),
        "dim": _DIM,
        "seed": seed,
        "centroids": centroids,
    }


def save_centroids(path: str, payload: dict[str, Any]) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=1)


def load_centroids(path: str) -> dict[str, Any]:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def nearest_centroid_id(vec: list[float], centroids: list[list[float]]) -> int:
    best_i, best_d = 0, float("inf")
    for i, c in enumerate(centroids):
        d = sum((a - b) ** 2 for a, b in zip(vec, c))
        if d < best_d:
            best_d, best_i = d, i
    return best_i


def ensure_centroids_file(
    root: str | None = None,
    rel_path: str = "data/centroids.json",
    n_centroids: int = 150,
) -> str:
    if root is None:
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = os.path.join(root, rel_path)
    killed = os.path.join(root, "data/killed.json")
    if not os.path.exists(out):
        payload = build_centroids(killed, n_centroids=n_centroids)
        save_centroids(out, payload)
    return out


def main() -> None:
    path = ensure_centroids_file()
    data = load_centroids(path)
    print(json.dumps({"path": path, "n_centroids": data.get("n_centroids"), "stand_in": data.get("stand_in")}))


if __name__ == "__main__":
    main()