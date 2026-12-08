"""Phase 2 tests — stdlib path must pass without optional deps."""
from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from idea_gen.conformal import promotion_threshold
from idea_gen.models import Candidate
from idea_gen.mome import CellParetoFront, MomeArchive, dominates
from idea_gen.operators import load_triz_matrix, triz_lookup
from idea_gen.portfolio import (
    dpp_shortlist,
    quality_weighted_vendi,
    top_k_by_quality,
)
from idea_gen.router import (
    ROUTER_OPTIONAL_AVAILABLE,
    sanitize_completion_params,
    router_info,
)
from idea_gen.schemas import VentureObjectives
from idea_gen.tournament import run_paired_tournament


def test_parameter_stripping_registry():
    info = router_info()
    assert info["litellm_available"] is False or isinstance(info["litellm_available"], bool)
    locked = sanitize_completion_params(
        "claude-sonnet-5-5",
        {"temperature": 0.7, "top_p": 0.9, "top_k": 40, "logit_bias": {1: 2}},
    )
    assert "temperature" not in locked and "top_p" not in locked and "top_k" not in locked
    assert "logit_bias" in locked
    unlocked = sanitize_completion_params(
        "gpt-4o",
        {"temperature": 0.7, "top_p": 0.9, "top_k": 40},
    )
    assert unlocked["temperature"] == 0.7
    assert unlocked["top_p"] == 0.9
    assert unlocked["top_k"] == 40
    # module imports without optional stack
    assert ROUTER_OPTIONAL_AVAILABLE in (True, False)


def test_autotriz_matrix_determinism():
    data = load_triz_matrix()
    m = data["matrix"]
    assert len(m) == 39 and len(m[0]) == 40
    a = triz_lookup(5, 12)
    b = triz_lookup(5, 12)
    assert a == b
    assert all(1 <= p <= 40 for p in a)


def test_mome_pareto_eviction():
    front = CellParetoFront()
    dom = Candidate(name="dom")
    dom.objectives = VentureObjectives(
        novelty_distance=0.9,
        technical_feasibility=0.9,
        economic_viability=0.9,
        defensibility_moat=0.9,
    )
    weak = Candidate(name="weak")
    weak.objectives = VentureObjectives(
        novelty_distance=0.4,
        technical_feasibility=0.4,
        economic_viability=0.4,
        defensibility_moat=0.4,
    )
    strong = Candidate(name="strong")
    strong.objectives = VentureObjectives(
        novelty_distance=0.95,
        technical_feasibility=0.5,
        economic_viability=0.6,
        defensibility_moat=0.3,
    )
    assert front.try_insert(weak) == "elite"
    assert front.try_insert(dom) == "elite"
    assert not any(o.candidate.name == "weak" for o in front.occupants)
    strong.objectives = VentureObjectives(
        novelty_distance=0.95,
        technical_feasibility=0.2,
        economic_viability=0.5,
        defensibility_moat=0.95,
    )
    assert front.try_insert(strong) == "elite"
    assert len(front.occupants) == 2
    assert dominates(
        (0.9, 0.9, 0.9, 0.9, 0.9),
        (0.4, 0.4, 0.4, 0.4, 0.4),
    )
    arch = MomeArchive()
    w2 = Candidate(name="weak2")
    w2.objectives = VentureObjectives(
        novelty_distance=0.4,
        technical_feasibility=0.4,
        economic_viability=0.4,
        defensibility_moat=0.4,
    )
    d2 = Candidate(name="dom2")
    d2.objectives = VentureObjectives(
        novelty_distance=0.9,
        technical_feasibility=0.9,
        economic_viability=0.9,
        defensibility_moat=0.9,
    )
    arch.insert(w2, map_key=(0, 1))
    arch.insert(d2, map_key=(0, 1))
    assert len(arch.cells[(0, 1)].occupants) == 1


def test_dpp_shortlist_qvs_beats_top_k():
    """Top-3 by quality are near-duplicate embeddings; DPP must swap in diversity."""

    def _unit(*coords: float) -> list[float]:
        v = list(coords) + [0.0] * (16 - len(coords))
        n = sum(x * x for x in v) ** 0.5
        return [x / n for x in v]

    # Indices 0–2: almost colinear (high mutual similarity). 3–4: orthogonal axes.
    embs = [
        _unit(1.0, 0.01),
        _unit(1.0, 0.02),
        _unit(1.0, 0.03),
        _unit(0.0, 1.0),
        _unit(0.0, 0.0, 1.0),
    ]
    qualities = [0.99, 0.98, 0.97, 0.86, 0.85]
    k = 3
    topk = top_k_by_quality(qualities, k)
    assert topk == [0, 1, 2]
    dpp_idx = dpp_shortlist(qualities, embs, k=k, theta=0.7)
    assert dpp_idx != topk
    qvs_top = quality_weighted_vendi([qualities[i] for i in topk], [embs[i] for i in topk])
    qvs_dpp = quality_weighted_vendi([qualities[i] for i in dpp_idx], [embs[i] for i in dpp_idx])
    assert qvs_dpp > qvs_top, (qvs_dpp, qvs_top, topk, dpp_idx)


def test_tournament_good_beats_bad_paired():
    good = Candidate(name="Known-Good custody seat")
    good.objectives = VentureObjectives(
        novelty_distance=0.8,
        technical_feasibility=0.7,
        economic_viability=0.95,
        defensibility_moat=0.6,
    )
    bad = Candidate(name="Known-Bad vague dashboard")
    bad.objectives = VentureObjectives(
        novelty_distance=0.2,
        technical_feasibility=0.3,
        economic_viability=0.1,
        defensibility_moat=0.1,
    )
    ranked = run_paired_tournament([bad, good], rounds=6, seed=42)
    assert ranked[0].name == good.name


def test_conformal_not_enough_data():
    r = promotion_threshold([0.1, 0.2], [False, True], alpha=0.15)
    assert r.status == "not_enough_data" and r.lambda_hat is None


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"PASS {name}")
    print("all phase2 tests passed")