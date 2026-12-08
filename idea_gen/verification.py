"""Verification hooks — STUBS. Never fake a verification result.

Every hook returns status ``not_run`` until a real integration is wired.
A survivor is never presented as verified on the strength of a stub.
"""
from __future__ import annotations

import json
import os
from datetime import date


def patent_prior_art_lookup(query: str) -> dict:
    """Patent / prior-art RAG lookup.

    TODO: index a patent corpus (Google Patents bulk, Lens.org API, or internal
    RAG) and run semantic search here. Until then, never claim prior-art clear
    or blocked.
    """
    return {
        "status": "not_run",
        "query": query,
        "detail": "TODO: wire patent/prior-art RAG; no lookup performed",
        "results": [],
    }


def unit_economics(cand: dict) -> dict:
    """Willingness-to-pay and buyer-count verification.

    TODO: replace with sourced market sizing (census/registries, comps, payer
    interviews). Arithmetic on candidate-supplied numbers is not verification.
    """
    return {
        "status": "not_run",
        "detail": "TODO: wire unit-economics evidence (not candidate self-report)",
        "price_per_month": cand.get("price_per_month"),
        "buyers": cand.get("buyers"),
    }


class PrepayTracker:
    """Kill-test tracker: 5 payers share 90 days of records, 2/5 prepay.

    ``log_outreach`` records outreach locally only. Prepay is never confirmed
    until a real payment path is wired.
    """

    def __init__(self, path: str):
        self.path = path
        self.records = []
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                self.records = json.load(f)

    def log_outreach(self, idea: str, payer: str, outcome: str, prepaid: bool = False):
        self.records.append({
            "date": date.today().isoformat(),
            "idea": idea,
            "payer": payer,
            "outcome": outcome,
            "prepaid": prepaid,
        })
        os.makedirs(os.path.dirname(self.path) or ".", exist_ok=True)
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.records, f, indent=1)

    def kill_test_status(self, idea: str) -> dict:
        """Return kill-test progress without faking pass/fail."""
        # TODO: confirm prepay via payment processor webhook / deposit, not a flag.
        rows = [r for r in self.records if r["idea"] == idea]
        prepaid = sum(1 for r in rows if r["prepaid"])
        return {
            "status": "not_run",
            "detail": "TODO: wire prepay confirmation; local outreach log only",
            "contacted": len(rows),
            "prepaid": prepaid,
            "kill_test": "5 payers share 90 days of records, 2/5 prepay",
            "verdict": "not_run",
        }