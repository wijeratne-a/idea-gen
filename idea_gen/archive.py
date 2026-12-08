"""MAP-Elites archive: Core Technical Mechanism x Payer Decision.

Elite per cell = highest fitness (gate score). QD-Score = sum of elite
fitnesses. Stored as JSON (default) with an optional SQLite mirror.
"""
from __future__ import annotations

import json
import os
import sqlite3

from .models import Candidate


class MapElites:
    def __init__(self, mechanism_axis: list[str], payer_decision_axis: list[str]):
        self.mechanism_axis = mechanism_axis
        self.payer_decision_axis = payer_decision_axis
        self.cells: dict[tuple[str, str], dict] = {}  # (mech, payer) -> {candidate, fitness}

    def cell_key(self, cand: Candidate) -> tuple[str, str]:
        mech = cand.mechanism if cand.mechanism in self.mechanism_axis else "other"
        payer = cand.payer_decision if cand.payer_decision in self.payer_decision_axis else "other"
        return mech, payer

    def insert(self, cand: Candidate, fitness: float) -> str:
        """Insert; returns 'elite' (new/ improved cell), 'rejected' (worse than elite)."""
        key = self.cell_key(cand)
        cur = self.cells.get(key)
        if cur is None or fitness > cur["fitness"]:
            self.cells[key] = {"candidate": cand, "fitness": fitness}
            return "elite"
        return "rejected"

    def qd_score(self) -> float:
        return sum(c["fitness"] for c in self.cells.values())

    def coverage(self) -> float:
        total = len(self.mechanism_axis) * len(self.payer_decision_axis)
        return len(self.cells) / total if total else 0.0

    def elites(self) -> list[dict]:
        return [{"mechanism": k[0], "payer_decision": k[1],
                 "name": v["candidate"].name, "fitness": v["fitness"]}
                for k, v in sorted(self.cells.items())]

    def to_json(self) -> dict:
        return {"qd_score": self.qd_score(), "coverage": self.coverage(),
                "cells": [{"mechanism": k[0], "payer_decision": k[1],
                           "fitness": v["fitness"],
                           "candidate": v["candidate"].__dict__}
                          for k, v in sorted(self.cells.items())]}

    def save(self, path: str):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_json(), f, indent=1)

    def save_sqlite(self, path: str):
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        con = sqlite3.connect(path)
        con.execute("CREATE TABLE IF NOT EXISTS elites "
                    "(mechanism TEXT, payer_decision TEXT, name TEXT, fitness REAL, "
                    "candidate_json TEXT, PRIMARY KEY (mechanism, payer_decision))")
        for k, v in self.cells.items():
            con.execute("INSERT OR REPLACE INTO elites VALUES (?,?,?,?,?)",
                        (k[0], k[1], v["candidate"].name, v["fitness"],
                         json.dumps(v["candidate"].__dict__)))
        con.commit()
        con.close()
