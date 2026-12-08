"""Phase 1 tests — stdlib only, imports production modules."""
from __future__ import annotations

import importlib
import json
import os
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from idea_gen.centroids import build_centroids, ensure_centroids_file, load_centroids
from idea_gen.grounding import GROUNDING_TOOLS
from idea_gen.models import Candidate
from idea_gen.schemas import (
    ELABORATED_RENDER_MAX_CHARS,
    GroundedClaim,
    IdeaGenome,
    TERSE_RENDER_MAX_CHARS,
    VentureObjectives,
)
from idea_gen.self_improve import (
    DIAGNOSIS_VALUES,
    FrozenScore,
    LoopState,
    ProposedEdit,
    apply_edit,
    diagnose,
    propose_one_edit,
    should_stop,
    stub_blank_candidates,
    stub_zero_survivor_summary,
)
from idea_gen.vector_store import SqliteVectorStandIn

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_schema_render_caps_and_objectives():
    VentureObjectives(novelty_distance=0.5, economic_viability=1.0)
    try:
        VentureObjectives(novelty_distance=1.5)
        assert False, "expected ValueError"
    except ValueError:
        pass
    g = IdeaGenome(
        idea_id="id1",
        island_id="i0",
        parent_ids=[],
        operator_arm="stub:vs",
        title="t",
        terse_render="x" * TERSE_RENDER_MAX_CHARS,
        elaborated_render="y" * ELABORATED_RENDER_MAX_CHARS,
        core_mechanism="m",
        contradiction_or_inversion="",
        target_icp_and_buyer="p",
        unit_economics_model="u",
    )
    assert len(g.terse_render) == TERSE_RENDER_MAX_CHARS
    claim = GroundedClaim(
        claim_text="gap",
        claim_type="prior_art_gap",
        source_system="openalex",
        verification_status="unverified",
    )
    assert claim.verification_status == "unverified"


def test_candidate_fields_preserved_and_genome_roundtrip():
    c = Candidate(
        name="N",
        payer="P",
        decision="D",
        price_per_month=10.0,
        buyers=5,
        repeat="monthly",
        incumbent="I",
        free_alternative="F",
        data_source="DS",
        aha="A",
        mechanism="record_custody_seat",
        payer_decision="pass_audit",
        method="vs",
        session=2,
        tam_usd=100.0,
        kill_test="KT",
        notes="note",
        elo=1500.0,
    )
    assert c.openskill_mu == 25.0 and c.openskill_sigma == 8.333
    g = IdeaGenome.from_candidate(c)
    kwargs = g.to_candidate_kwargs()
    c2 = Candidate(**{**c.__dict__, **kwargs})
    assert c2.name == c.name and c2.elo == c.elo and c2.payer == c.payer


def test_grounding_no_keys_no_crash():
    for key in (
        "USPTO_ODP_API_KEY",
        "OPENALEX_API_KEY",
        "SEMANTIC_SCHOLAR_API_KEY",
        "EXA_API_KEY",
    ):
        os.environ.pop(key, None)
    assert GROUNDING_TOOLS["uspto_odp_search"]("widget")["status"] == "not_configured"
    assert GROUNDING_TOOLS["openalex_works_search"]("ai")["status"] == "not_configured"
    assert GROUNDING_TOOLS["exa_search"]("market")["status"] == "not_configured"
    assert GROUNDING_TOOLS["semantic_scholar_papers_batch"]([])["status"] == "not_run"
    assert GROUNDING_TOOLS["semantic_scholar_papers_batch"](["abc"])["status"] == "not_configured"
    # SEC has no key requirement but tests must not hit network — patch if needed
    import idea_gen.grounding as gr

    def fake_json_get(url, headers=None, timeout=30.0):
        return {"stub": True}

    orig = gr._json_get
    gr._json_get = fake_json_get
    try:
        r = GROUNDING_TOOLS["sec_edgar_company_search"]("Acme")
        assert r["status"] == "ok"
    finally:
        gr._json_get = orig


def test_vector_store_roundtrip_and_search():
    with tempfile.TemporaryDirectory() as td:
        db = os.path.join(td, "vs.sqlite")
        store = SqliteVectorStandIn(db)
        store.upsert("1", "district clerk record custody minutes", [1.0, 0.0, 0.0])
        store.upsert("2", "taco truck loyalty surfers", [0.0, 1.0, 0.0])
        got = store.get("1")
        assert got and got["dense_vector"][0] == 1.0
        hits = store.search_hybrid("district clerk", [1.0, 0.0, 0.0], limit=2)
        assert hits and hits[0].doc_id in ("1", "2")
        store.close()


def test_centroids_stand_in_metadata():
    killed = os.path.join(ROOT, "data/killed.json")
    payload = build_centroids(killed, n_centroids=120)
    assert payload["stand_in"] is True
    assert 100 <= payload["n_centroids"] <= 300
    path = ensure_centroids_file(ROOT, "data/centroids.json", n_centroids=150)
    data = load_centroids(path)
    assert data.get("stand_in") is True
    assert 100 <= int(data.get("n_centroids", 0)) <= 300


def test_self_improve_diagnose_taxonomy_only():
    summary = stub_zero_survivor_summary()
    candidates = stub_blank_candidates()
    diag, _ = diagnose(summary, candidates)
    assert diag in DIAGNOSIS_VALUES
    assert diag == "missing_data"


def test_self_improve_stop_rules_and_forbidden():
    score = FrozenScore()
    edit_ok = ProposedEdit(target="config.yaml", description="x")
    state = LoopState(no_improvement_streak=5)
    stop, reason = should_stop(state, score, edit_ok)
    assert stop and "5 iterations" in reason

    state2 = LoopState(last_kill_reason="gate_2", same_reason_streak=2)
    stop2, reason2 = should_stop(state2, score, edit_ok, dominant_kill_reason="gate_2")
    assert stop2 and "3 straight" in reason2

    bad = ProposedEdit(target="idea_gen/evaluator.py", description="nope")
    refused = apply_edit(bad, dry_run=False)
    assert refused["status"] == "refused"
    stop3, _ = should_stop(LoopState(), score, bad)
    assert stop3


def test_self_improve_propose_one_edit():
    diag, ev = diagnose(stub_zero_survivor_summary(), stub_blank_candidates())
    edit = propose_one_edit(diag, ev)
    assert edit.target and edit.description


def test_killed_json_140_entries():
    data = json.load(open(os.path.join(ROOT, "data/killed.json"), encoding="utf-8"))
    assert data.get("count") == 140
    assert len(data["entries"]) == 140


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"PASS {name}")
    print("all phase1 tests passed")