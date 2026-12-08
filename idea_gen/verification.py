"""Verification hooks — STUBS. Never fake a verification result.

Every hook returns status 'not_run' (or 'not_configured') until a real
integration is wired. A survivor is never presented as verified on the
strength of a stub.
"""
from __future__ import annotations

import json
import os
from datetime import date


def patent_prior_art_lookup(query: str) -> dict:
    """Patent / prior-art RAG lookup. NOT CONFIGURED — no index exists yet.

    To wire: point at a patent corpus (e.g. Google Patents public data,
    Lens API) and replace this body; keep the 'not_run' contract for
    unconfigured calls.
    """
    return {"status": "not_run", "query": query,
            "detail": "patent/prior-art RAG not configured; no lookup performed",
            "results": []}


def unit_economics(cand: dict) -> dict:
    """Toy arithmetic from the candidate's own numbers — NOT market evidence.

    Returns buyers x price math only. Labelled clearly; it does not verify
    willingness to pay.
    """
    price = cand.get("price_per_month")
    buyers = cand.get("buyers")
    if price is None or not buyers:
        return {"status": "not_run",
                "detail": "unit-economics model needs price_per_month and buyers; not supplied"}
    tam = price * 12 * buyers
    return {"status": "model_only", "tam_usd": tam,
            "detail": "arithmetic from candidate-supplied numbers only; "
                      "does NOT verify buyers, price, or willingness to pay"}


class PrepayTracker:
    """Kill-test tracker: 5 payers share 90 days of records, 2/5 prepay.

    Records outreach only. No prepay is ever recorded without a real payer.
    """

    def __init__(self, path: str):
        self.path = path
        self.records = []
        if os.path.exists(path):
            self.records = json.load(open(path, encoding="utf-8"))

    def log_outreach(self, idea: str, payer: str, outcome: str, prepaid: bool = False):
        self.records.append({"date": date.today().isoformat(), "idea": idea,
                             "payer": payer, "outcome": outcome, "prepaid": prepaid})
        os.makedirs(os.path.dirname(self.path) or ".", exist_ok=True)
        json.dump(self.records, open(self.path, "w", encoding="utf-8"), indent=1)

    def kill_test_status(self, idea: str) -> dict:
        rows = [r for r in self.records if r["idea"] == idea]
        prepaid = sum(1 for r in rows if r["prepaid"])
        return {"status": "not_run" if not rows else "in_progress",
                "contacted": len(rows), "prepaid": prepaid,
                "kill_test": "5 payers share 90 days of records, 2/5 prepay",
                "verdict": ("PASS" if prepaid >= 2 else
                            "FAIL" if len(rows) >= 5 else "not_run")}
