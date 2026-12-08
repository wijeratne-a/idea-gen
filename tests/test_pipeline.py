"""Smoke tests: dedup, MAP-Elites insertion, gate kill logic, killed-list block."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from idea_gen.archive import MapElites
from idea_gen.config import load_config
from idea_gen.dedup import DedupMemory, KilledList, tfidf_cosine
from idea_gen.evaluator import evaluate
from idea_gen.generators import cross_breed, elo_tournament
from idea_gen.llm_parse import parse_pipe_candidates
from idea_gen.models import Candidate
from idea_gen.verification import patent_prior_art_lookup, unit_economics, PrepayTracker


def test_dedup_exact_and_cosine():
    d = DedupMemory(0.95, 0.70)
    d.add("district clerk of record for small special districts")
    dup, reason, _ = d.check("district clerk of record for small special districts")
    assert dup and "exact" in reason, reason
    dup, _, _ = d.check("completely unrelated taco truck loyalty program for surfers")
    assert not dup
    assert abs(tfidf_cosine("a b c", "a b c") - 1.0) < 1e-9


def test_map_elites_insertion():
    m = MapElites(["record_custody_seat"], ["pass_audit"])
    a = Candidate(name="A", mechanism="record_custody_seat", payer_decision="pass_audit")
    b = Candidate(name="B", mechanism="record_custody_seat", payer_decision="pass_audit")
    assert m.insert(a, 7.0) == "elite"
    assert m.insert(b, 5.0) == "rejected"
    assert m.insert(b, 8.0) == "elite"
    assert m.qd_score() == 8.0
    assert m.coverage() == 1.0


def test_gate_kill_logic():
    cfg = load_config()
    blank = Candidate(name="Blank dashboard idea")
    r = evaluate(blank, cfg["gates"])
    assert not r.passed and r.failed_gates, "blank candidate must fail gates"
    assert r.kill_reason and r.improved_version, "kill must carry reason + improved version"
    good = Candidate(name="Good", payer="small CA special districts",
                     decision="file state financial reports on time",
                     incumbent="Streamline (websites only)",
                     free_alternative="state portal (filing only, no custody)",
                     data_source="State Controller non-filer list (public)",
                     aha="the minutes archive nobody keeps IS the product",
                     price_per_month=500, buyers=1200,
                     kill_test="15 calls to non-filers; kill if <2 paid pilots")
    r2 = evaluate(good, cfg["gates"])
    assert r2.passed, r2.failed_gates
    assert r2.score == 10.0


def test_killed_list_blocks():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    kl = KilledList(os.path.join(root, "data/killed.json"))
    assert len(kl.entries) >= 100, len(kl.entries)
    entry, score = kl.match("District Clerk-of-Record for small CA independent special districts")
    assert entry is not None, "known survivor/killed entry must match"
    entry, _ = kl.match("taco truck loyalty program")
    assert entry is None


def test_llm_parse_strict():
    text = """\
# header ignored
Good | small districts | file on time | 500 | 1200 | record_custody_seat | pass_audit
too | few | pipes
Bad | x | y | free | 10 | m | n
Partial | a | b | 50 | | mechanism | axis
Extra | a | b | 50 | 10 | m | n | trailing
"""
    rows, dropped = parse_pipe_candidates(text)
    assert len(rows) == 1, rows
    assert rows[0]["name"] == "Good"
    assert rows[0]["price_per_month"] == 500.0
    assert rows[0]["buyers"] == 1200
    assert len(dropped) == 4, dropped


def test_verification_stubs_not_run():
    assert patent_prior_art_lookup("widget seal")["status"] == "not_run"
    assert unit_economics({"price_per_month": 500, "buyers": 100})["status"] == "not_run"
    t = PrepayTracker(os.path.join(os.path.dirname(__file__), "_prepay_test.json"))
    t.log_outreach("idea-x", "payer", "called", prepaid=True)
    st = t.kill_test_status("idea-x")
    assert st["status"] == "not_run" and st["verdict"] == "not_run"
    os.remove(t.path)


def test_cross_breed_and_elo():
    a = Candidate(name="A", payer="small districts", mechanism="record_custody_seat",
                  payer_decision="pass_audit")
    b = Candidate(name="B", payer="mines", mechanism="evidence_audit_file",
                  payer_decision="avoid_fine_penalty")
    child = cross_breed(a, b, 0)
    assert child.payer == a.payer and child.mechanism == b.mechanism
    r = {id(a): type("R", (), {"passed": True, "score": 9.0})(),
         id(b): type("R", (), {"passed": True, "score": 5.0})()}
    ranked = elo_tournament([a, b], r, rounds=1)
    assert ranked[0] is a


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print(f"PASS {name}")
    print("all smoke tests passed")
