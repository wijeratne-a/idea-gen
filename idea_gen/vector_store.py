"""STAND-IN vector store: sqlite3 + FTS5 hybrid search (stdlib only).

Dense vectors are stored as JSON blobs alongside FTS5 BM25 text search.
This is NOT production Qdrant — swap via ``config.yaml``::

    vector_store:
      backend: sqlite_standin  # | qdrant (Phase 2+)

Optional ``sqlite-vec`` is used only when already importable; it is never required.
"""
from __future__ import annotations

import json
import math
import os
import sqlite3
import struct
from dataclasses import dataclass
from typing import Any

STAND_IN_LABEL = "sqlite_standin"


def _blob_pack_vector(vec: list[float]) -> bytes:
    return struct.pack(f"{len(vec)}f", *vec)


def _blob_unpack_vector(blob: bytes) -> list[float]:
    n = len(blob) // 4
    return list(struct.unpack(f"{n}f", blob))


def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(x * x for x in b))
    return dot / (na * nb) if na and nb else 0.0


@dataclass
class VectorHit:
    doc_id: str
    text: str
    score: float
    metadata: dict[str, Any]


class SqliteVectorStandIn:
    """Hybrid dense + FTS5 search over a local SQLite file."""

    def __init__(self, path: str):
        self.path = path
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        self._conn = sqlite3.connect(path)
        self._conn.row_factory = sqlite3.Row
        self._ensure_schema()

    def _ensure_schema(self) -> None:
        cur = self._conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS documents (
                doc_id TEXT PRIMARY KEY,
                text TEXT NOT NULL,
                metadata_json TEXT NOT NULL DEFAULT '{}',
                dense_blob BLOB
            )
            """
        )
        cur.execute(
            """
            CREATE VIRTUAL TABLE IF NOT EXISTS documents_fts USING fts5(
                doc_id UNINDEXED,
                text
            )
            """
        )
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    def upsert(
        self,
        doc_id: str,
        text: str,
        dense_vector: list[float] | None = None,
        metadata: dict[str, Any] | None = None,
    ) -> None:
        meta = json.dumps(metadata or {})
        blob = _blob_pack_vector(dense_vector) if dense_vector else None
        cur = self._conn.cursor()
        cur.execute(
            """
            INSERT INTO documents (doc_id, text, metadata_json, dense_blob)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(doc_id) DO UPDATE SET
              text=excluded.text,
              metadata_json=excluded.metadata_json,
              dense_blob=excluded.dense_blob
            """,
            (doc_id, text, meta, blob),
        )
        cur.execute("DELETE FROM documents_fts WHERE doc_id = ?", (doc_id,))
        cur.execute("INSERT INTO documents_fts (doc_id, text) VALUES (?, ?)", (doc_id, text))
        self._conn.commit()

    def get(self, doc_id: str) -> dict[str, Any] | None:
        row = self._conn.execute(
            "SELECT doc_id, text, metadata_json, dense_blob FROM documents WHERE doc_id = ?",
            (doc_id,),
        ).fetchone()
        if not row:
            return None
        vec = _blob_unpack_vector(row["dense_blob"]) if row["dense_blob"] else None
        return {
            "doc_id": row["doc_id"],
            "text": row["text"],
            "metadata": json.loads(row["metadata_json"]),
            "dense_vector": vec,
        }

    def search_hybrid(
        self,
        query_text: str,
        query_vector: list[float] | None = None,
        limit: int = 10,
        alpha: float = 0.5,
    ) -> list[VectorHit]:
        """Combine FTS5 BM25 rank with dense cosine (when vectors exist)."""
        fts_query = " ".join(
            f'"{w}"' for w in query_text.split() if w.strip()
        ) or query_text
        try:
            fts_rows = self._conn.execute(
                """
                SELECT doc_id, text, bm25(documents_fts) AS rank
                FROM documents_fts
                WHERE documents_fts MATCH ?
                ORDER BY rank
                LIMIT ?
                """,
                (fts_query, limit * 3),
            ).fetchall()
        except sqlite3.OperationalError:
            fts_rows = []
        fts_scores: dict[str, float] = {}
        for r in fts_rows:
            # bm25 returns negative — lower is better
            fts_scores[r["doc_id"]] = 1.0 / (1.0 + max(0.0, -float(r["rank"])))

        candidates: dict[str, dict] = {}
        if fts_rows:
            for r in fts_rows:
                candidates[r["doc_id"]] = {"text": r["text"], "fts": fts_scores.get(r["doc_id"], 0.0)}
        else:
            for row in self._conn.execute("SELECT doc_id, text FROM documents LIMIT ?", (limit * 3,)):
                candidates[row["doc_id"]] = {"text": row["text"], "fts": 0.0}

        dense_scores: dict[str, float] = {}
        if query_vector:
            for doc_id in list(candidates):
                row = self._conn.execute(
                    "SELECT dense_blob FROM documents WHERE doc_id = ?", (doc_id,)
                ).fetchone()
                if row and row["dense_blob"]:
                    vec = _blob_unpack_vector(row["dense_blob"])
                    dense_scores[doc_id] = cosine_similarity(query_vector, vec)

        hits: list[VectorHit] = []
        for doc_id, info in candidates.items():
            d = dense_scores.get(doc_id, 0.0)
            f = info["fts"]
            if query_vector:
                score = alpha * d + (1.0 - alpha) * f
            else:
                score = f
            meta_row = self._conn.execute(
                "SELECT metadata_json FROM documents WHERE doc_id = ?", (doc_id,)
            ).fetchone()
            meta = json.loads(meta_row["metadata_json"]) if meta_row else {}
            hits.append(VectorHit(doc_id=doc_id, text=info["text"], score=score, metadata=meta))
        hits.sort(key=lambda h: h.score, reverse=True)
        return hits[:limit]


def open_vector_store(cfg: dict, root: str | None = None) -> SqliteVectorStandIn:
    vs = cfg.get("vector_store") or {}
    backend = vs.get("backend", "sqlite_standin")
    if backend != STAND_IN_LABEL:
        raise NotImplementedError(
            f"vector_store.backend={backend!r} is not implemented in Phase 1; "
            "use sqlite_standin or wait for Qdrant wiring (Phase 2)."
        )
    if root is None:
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    rel = vs.get("sqlite_path", "data/vector_store.sqlite")
    path = rel if os.path.isabs(rel) else os.path.join(root, rel)
    return SqliteVectorStandIn(path)