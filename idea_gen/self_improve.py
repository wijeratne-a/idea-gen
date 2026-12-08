"""Self-improvement loop (MASTER_PLAN §4) — diagnose, one edit, A/B, stop rules.

Forbidden targets: evaluator, 10 gates, data/killed.json, verification pass/fail semantics.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import time
from dataclasses import asdict, dataclass, field
from typing import Any, Literal

from idea_gen.config import load_config
from idea_gen.models import Candidate

Diagnosis = Literal[
    "mode_collapse",
    "low_divergence",
    "evaluator_too_strict_or_loose",
    "missing_data",
    "fake_verification",
]

DIAGNOSIS_VALUES: frozenset[str] = frozenset(
    {
        "mode_collapse",
        "low_divergence",
        "evaluator_too_strict_or_loose",
        "missing_data",
        "fake_verification",
    }
)

FORBIDDEN_PATH_PATTERNS = [
    re.compile(r"idea_gen/evaluator\.py"),
    re.compile(r"data/killed\.json"),
    re.compile(r"idea_gen/verification\.py"),
    re.compile(r"gates"),
]

MAX_NO_IMPROVEMENT = 5
MAX_SAME_REASON_KILLS = 3


@dataclass
class FrozenScore:
    """MOQD hypervolume proxy via QD-Score until MOME lands."""

    qd_score: float = 0.0
    moqd_hypervolume_proxy: float = 0.0
    coverage: float = 0.0
    survivor_rate: float = 0.0
    survivors_passing_1_1: int = 0
    survivors_passing_1_2: int = 0
    kill_reasons_by_gate: dict[str, int] = field(default_factory=dict)
    novelty_distance_samples: list[float] = field(default_factory=list)
    qvs_placeholder: float = 0.0

    def improvement_over(self, baseline: FrozenScore) -> bool:
        if self.survivor_rate > baseline.survivor_rate:
            return True
        if self.moqd_hypervolume_proxy > baseline.moqd_hypervolume_proxy:
            return True
        if self.survivors_passing_1_1 + self.survivors_passing_1_2 > (
            baseline.survivors_passing_1_1 + baseline.survivors_passing_1_2
        ):
            return True
        return False


def freeze_score(summary: dict[str, Any]) -> FrozenScore:
    gates = summary.get("kill_reasons_by_gate") or {}
    nov = summary.get("novelty_distance_samples") or []
    qd = float(summary.get("qd_score") or 0.0)
    return FrozenScore(
        qd_score=qd,
        moqd_hypervolume_proxy=qd,
        coverage=float(summary.get("coverage") or 0.0),
        survivor_rate=float(summary.get("survivor_rate") or 0.0),
        survivors_passing_1_1=int(summary.get("survivors_passing_1_1") or 0),
        survivors_passing_1_2=int(summary.get("survivors_passing_1_2") or 0),
        kill_reasons_by_gate={str(k): int(v) for k, v in gates.items()},
        novelty_distance_samples=[float(x) for x in nov],
        qvs_placeholder=float(summary.get("qvs_placeholder") or 0.0),
    )


def _candidate_missing_data(c: dict[str, Any]) -> bool:
    blanks = (
        not (c.get("incumbent") or "").strip()
        or not (c.get("payer") or "").strip()
        or c.get("price_per_month") in (None, "", 0)
        or not (c.get("data_source") or "").strip()
    )
    return blanks


def diagnose(summary: dict[str, Any], candidates: list[dict[str, Any]] | None = None) -> tuple[Diagnosis, dict]:
    """Return exactly one taxonomy label + evidence dict."""
    candidates = candidates or []
    verification = summary.get("verification") or {}
    if any(str(v).lower() in ("pass", "passed", "verified") for v in verification.values()):
        return "fake_verification", {"verification": verification}

    if candidates:
        missing = sum(1 for c in candidates if _candidate_missing_data(c))
        if missing >= max(1, len(candidates) // 2):
            return "missing_data", {"missing_field_candidates": missing, "total": len(candidates)}

    kill_gates = summary.get("kill_reasons_by_gate") or {}
    blank_kills = int(kill_gates.get("gate_2_incumbent", 0)) + int(kill_gates.get("gate_1_payer", 0))
    generated = int(summary.get("generated") or 0)
    survivors = int(summary.get("survivors") or 0)
    if generated > 0 and survivors == 0 and blank_kills >= generated // 2:
        return "missing_data", {"generated": generated, "survivors": survivors, "blank_kills": blank_kills}

    clusters = int(summary.get("occupied_cells") or summary.get("clusters") or 0)
    if clusters <= 1 and generated >= 10:
        sim = float(summary.get("mean_pairwise_similarity") or 0.0)
        if sim >= 0.85:
            return "mode_collapse", {"mean_pairwise_similarity": sim, "clusters": clusters}
        return "low_divergence", {"clusters": clusters, "generated": generated}

    if survivors == 0 and blank_kills == 0 and generated > 0:
        return "evaluator_too_strict_or_loose", {"kill_reasons_by_gate": kill_gates}

    if survivors == 0:
        return "missing_data", {"generated": generated, "survivors": survivors}

    return "low_divergence", {"survivors": survivors, "clusters": clusters}


@dataclass
class ProposedEdit:
    target: str
    description: str
    patch: dict[str, Any] = field(default_factory=dict)


def _forbidden_edit(target: str) -> bool:
    for pat in FORBIDDEN_PATH_PATTERNS:
        if pat.search(target):
            return True
    return False


def propose_one_edit(diagnosis: Diagnosis, evidence: dict) -> ProposedEdit:
    """Exactly one edit suggestion for the diagnosed failure."""
    if diagnosis == "missing_data":
        return ProposedEdit(
            target="idea_gen/generators.py",
            description="Populate incumbent/payer/price/data_source from grounding hooks before generation",
            patch={"action": "wire_grounding_prefill"},
        )
    if diagnosis == "mode_collapse":
        return ProposedEdit(
            target="config.yaml",
            description="Increase operator diversity: raise vs_novelty_p tail cutoff and rotate SIT templates",
            patch={"sampler.vs_novelty_p": 0.12},
        )
    if diagnosis == "low_divergence":
        return ProposedEdit(
            target="config.yaml",
            description="Widen MAP-Elites mechanism axis coverage in stub generator sessions",
            patch={"sampler.sessions_default": "+2"},
        )
    if diagnosis == "fake_verification":
        return ProposedEdit(
            target="idea_gen/grounding.py",
            description="Require external registry lookup before marking claims verified",
            patch={"action": "enforce_external_only"},
        )
    return ProposedEdit(
        target="prompts/vs.md",
        description="Tighten payer-decision prompt to name incumbent and data source explicitly",
        patch={"action": "prompt_payer_fields"},
    )


def apply_edit(edit: ProposedEdit, dry_run: bool = True) -> dict[str, Any]:
    if _forbidden_edit(edit.target):
        return {"status": "refused", "reason": "forbidden target", "edit": asdict(edit)}
    if dry_run:
        return {"status": "dry_run", "edit": asdict(edit)}
    return {"status": "applied", "edit": asdict(edit)}


@dataclass
class LoopState:
    iteration: int = 0
    no_improvement_streak: int = 0
    last_kill_reason: str = ""
    same_reason_streak: int = 0
    baseline: FrozenScore | None = None
    stopped: bool = False
    stop_reason: str = ""


def should_stop(
    state: LoopState,
    score: FrozenScore,
    edit: ProposedEdit,
    dominant_kill_reason: str = "",
) -> tuple[bool, str]:
    if score.survivors_passing_1_1 >= 1 and score.survivors_passing_1_2 >= 1:
        return True, "survivor passes §1.1 and §1.2"
    if _forbidden_edit(edit.target):
        return True, "proposed edit touches forbidden target"
    if state.no_improvement_streak >= MAX_NO_IMPROVEMENT:
        return True, "5 iterations without improvement"
    if dominant_kill_reason and dominant_kill_reason == state.last_kill_reason:
        streak = state.same_reason_streak + 1
        if streak >= MAX_SAME_REASON_KILLS:
            return True, "3 straight kills on the same reason"
    return False, ""


def stub_zero_survivor_summary() -> dict[str, Any]:
    """Dec 8-style stub run: blank fields → gate kills by design."""
    return {
        "generated": 30,
        "deduped": 1,
        "survivors": 0,
        "survivor_rate": 0.0,
        "qd_score": 0.0,
        "coverage": 0.0,
        "occupied_cells": 0,
        "kill_reasons_by_gate": {
            "gate_1_payer": 8,
            "gate_2_incumbent": 21,
        },
        "verification": {"patent_rag": "not_run", "unit_economics": "not_run"},
    }


def stub_blank_candidates() -> list[dict[str, Any]]:
    return [
        {"name": f"stub-{i}", "payer": "", "incumbent": "", "price_per_month": None, "data_source": ""}
        for i in range(10)
    ]


def append_run_log(path: str, record: dict[str, Any]) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")


def run_self_improve_loop(
    summary: dict[str, Any],
    candidates: list[dict[str, Any]],
    log_path: str,
    dry_run: bool = True,
) -> dict[str, Any]:
    state = LoopState()
    state.baseline = freeze_score(summary)
    dominant = ""
    if summary.get("kill_reasons_by_gate"):
        dominant = max(summary["kill_reasons_by_gate"], key=summary["kill_reasons_by_gate"].get)

    diag, evidence = diagnose(summary, candidates)
    edit = propose_one_edit(diag, evidence)
    score = freeze_score(summary)
    stop, stop_reason = should_stop(state, score, edit, dominant_kill_reason=dominant)
    result = apply_edit(edit, dry_run=dry_run)
    record = {
        "ts": time.time(),
        "iteration": state.iteration,
        "diagnosis": diag,
        "evidence": evidence,
        "edit": asdict(edit),
        "result": result,
        "frozen_score": asdict(score),
        "stop": stop,
        "stop_reason": stop_reason,
    }
    append_run_log(log_path, record)
    return record


def main() -> None:
    parser = argparse.ArgumentParser(description="idea-gen self-improve loop")
    parser.add_argument("--dry-run", action="store_true", help="Diagnose one cycle without applying edits")
    parser.add_argument("--log", default="runs/self_improve.jsonl", help="JSONL run log path")
    parser.add_argument("--summary", default=None, help="Path to summary.json from a pipeline run")
    args = parser.parse_args()
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    log_path = args.log if os.path.isabs(args.log) else os.path.join(root, args.log)

    if args.summary:
        summary = json.load(open(args.summary, encoding="utf-8"))
        candidates = summary.get("candidates") or []
    else:
        summary = stub_zero_survivor_summary()
        candidates = stub_blank_candidates()

    record = run_self_improve_loop(summary, candidates, log_path, dry_run=args.dry_run or True)
    print(json.dumps(record, indent=2))


if __name__ == "__main__":
    main()