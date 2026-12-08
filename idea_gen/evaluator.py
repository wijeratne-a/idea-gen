"""Gate checker: Akil's 10 gates (AGENTS.md) + LOOP_BRIEF hard filters.

A hard fail on any gate kills the idea — no dressing it up. $50M+ is NOT a
gate (dropped 2026-11-11); the $3M/yr floor from LOOP_BRIEF is the size
check, and the plausible path to $50M is recorded as a ranking signal only.
Hardware / capital / permits / team are NOT kills (limitations lifted
2026-11-08) — gate 6 is "buildable v1", not "pure software v1".

Kill-plus-improve (2026-11-12): every kill logs a 1-sentence kill reason AND
an improved version that fixes that exact reason (change payer, data source,
decision, or repeat shape) before moving on.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .models import Candidate

GATE_NAMES = [
    "payer_decision",      # 1. named payer + decision, spends already, cost of error
    "incumbent_free",      # 2. incumbent + consulting firm + free/gov version named
    "data_access",         # 3. data ownable / obtainable in <90 days
    "edge",                # 4. existing data / credibility / distribution / asset
    "saas_vs_consulting",  # 5. same forecast sold repeatedly, minimal customization
    "buildable_v1",        # 6. v1 buildable in weeks from public/existing data
    "validation",          # 7. backtestable against known outcomes before selling
    "works",               # 8. real payer will pay repeatedly for a real decision
    "aha",                 # 9. one flip sentence, not "better dashboard"
    "distribution",        # 10. reach first 10 without a 6+ month enterprise cycle
]


@dataclass
class GateResult:
    passed: bool
    failed_gates: list[str] = field(default_factory=list)
    score: float = 0.0  # 0..10, mean of per-gate pass (1.0) / fail (0.0), x10
    kill_reason: str = ""
    improved_version: str = ""
    notes: list[str] = field(default_factory=list)


def _improve(cand: Candidate, gate: str) -> str:
    """Improved version fixing the exact kill reason (change one lever)."""
    fixes = {
        "payer_decision": ("Change the payer: sell to the counterparty / insurer / "
                           "auditor who already pays when this decision goes wrong, "
                           "not the sufferer who holds no budget."),
        "incumbent_free": ("Change the decision: narrow to the sub-decision the "
                           "incumbent's platform cannot credibly serve (cross-platform "
                           "record, outside-party evidence) instead of the owned core."),
        "data_access": ("Change the data source: partner with the holder of the "
                        "90-day log (lab, broker, auditor channel) instead of "
                        "collecting it yourself."),
        "edge": ("Change the wedge: enter through a partner/channel that already "
                 "touches the buyer (auditor, broker, association) instead of "
                 "cold distribution."),
        "saas_vs_consulting": ("Change the repeat shape: productize the one "
                               "repeatable artifact (the evidence file, the filing "
                               "seat) and sell the bespoke work as a one-off, not the core."),
        "buildable_v1": ("Change the v1: concierge/manual-first delivery of the "
                         "finished outcome, software only after the first paid pilots."),
        "validation": ("Change the validation: find a pilot data source with "
                       "known outcomes (a non-filer list, a 90-day log from one "
                       "payer) and backtest before selling, not after."),
        "works": ("Change the kill test: 5 payers share 90 days of records, "
                  "2/5 prepay — if nobody prepays, the decision is not real."),
        "aha": ("Restate as one flip: the record nobody saves IS the product; "
                "if no flip exists, the idea is a dashboard and stays killed."),
        "distribution": ("Change the channel: sell through the channel that "
                         "already visits the buyer (auditor re-check, broker "
                         "renewal, association list) instead of direct enterprise sales."),
    }
    return f"[fix: {gate}] {fixes.get(gate, 'Reframe the payer/decision/data and re-test.')}"


def evaluate(cand: Candidate, gates_cfg: dict, killed_match=None) -> GateResult:
    """Score a candidate. Fields left blank = gate not evidenced = fail.

    This is a checker, not a researcher: it scores what the candidate record
    claims. Empty payer/incumbent/data fields fail their gates; a real
    deployment should fill them from research first (see verification.py).
    """
    failed: list[str] = []
    notes: list[str] = []

    if not cand.payer.strip() or not cand.decision.strip():
        failed.append("payer_decision")
        notes.append("no named payer + decision")
    if not cand.incumbent.strip():
        failed.append("incumbent_free")
        notes.append("no incumbent named (free alternative also required)")
    elif not cand.free_alternative.strip():
        notes.append("incumbent named; free alternative not stated (warning only)")
    if not cand.data_source.strip():
        failed.append("data_access")
        notes.append("no data source obtainable in <90 days")
    if not cand.aha.strip():
        failed.append("aha")
        notes.append("no one-sentence aha")
    if cand.mechanism == "concierge_service" and "repeat" not in (cand.repeat or "").lower() \
            and not cand.repeat.strip():
        failed.append("saas_vs_consulting")
        notes.append("concierge shape with no repeat mechanism stated")
    if not cand.kill_test.strip():
        failed.append("validation")
        notes.append("no kill test stated (backtest / prepay test missing)")
    if not cand.tam():
        failed.append("works")
        notes.append("no TAM arithmetic (buyers x price) — cannot show a payer pays repeatedly")
    elif gates_cfg.get("tam_floor_is_kill") and (cand.tam() or 0) < gates_cfg.get("tam_floor_usd", 3000000):
        failed.append("works")
        notes.append(f"TAM ${cand.tam():,.0f} below ${gates_cfg.get('tam_floor_usd', 3000000):,.0f}/yr floor")
    if killed_match:
        failed.append("incumbent_free")
        notes.append(f"near-duplicate of killed list entry: {killed_match[0]['name']} "
                     f"(score {killed_match[1]:.2f})")

    # Gates that cannot be checked from the record alone are scored neutral:
    # edge / buildable_v1 / distribution default to pass unless contradicted,
    # but are flagged as unverified in notes so a human sees the gap.
    for g in ("edge", "buildable_v1", "distribution"):
        notes.append(f"{g}: unverified from record — confirm before presenting")

    score = round(10 * (len(GATE_NAMES) - len(failed)) / len(GATE_NAMES), 2)
    res = GateResult(passed=not failed, failed_gates=failed, score=score, notes=notes)
    if failed:
        gate = failed[0]
        res.kill_reason = (f"Killed on {gate}: {notes[0] if notes else gate}."
                           if notes else f"Killed on {gate}.")
        res.improved_version = _improve(cand, gate)
    return res
