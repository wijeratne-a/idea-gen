"""Generators: multi-session runner, stub backend, Elo tournament, cross-breed.

Backends:
- stub (default): deterministic combinatorial generation — mechanism x
  payer-decision x angle. Runs offline, no LLM, no API key. Candidates are
  scaffolds: the evaluator scores what the record claims, and blank fields
  fail their gates, so stub output is a funnel input, not a survivor list.
- openai / anthropic (Tier 1, commercial APIs): render the prompt templates
  in prompts/ and call the provider. Requires OPENAI_API_KEY /
  ANTHROPIC_API_KEY in env. Not wired to a network call here beyond the
  standard library; see README Tier 1.
- local (Tier 2, open-weight): OpenAI-compatible endpoint at
  OPENAI_BASE_URL, sampler settings T 1.0-1.3 + DRY + XTC (llama.cpp
  samplers) configured server-side. See README Tier 2.

Elo tournament: pairwise debates scored by gate survival; Elo ranks
survivors, it never rescues a kill.
"""
from __future__ import annotations

import hashlib
import itertools
import json
import os
import random
import urllib.request

from .bandits import DiscountedUCB, default_routing_arms, reward_from_archive
from .dedup import DedupMemory, KilledList
from .evaluator import evaluate
from .llm_parse import parse_pipe_candidates as parse_llm_lines
from .models import Candidate, render_template
from .mome import MomeArchive, stub_objectives_from_fitness
from .operators import OperatorContext, operator_generate
from .router import sanitize_completion_params
from .tournament import paired_renders, run_paired_tournament

ANGLES = [
    "public registries / license lists — mandated recurring job nobody owns",
    "failure, fine, and insurance-claim data worked backward to the buyer",
    "insurer / lender / franchisor-imposed requirements",
    "overlooked physical infrastructure with inspection duties",
    "laws with future effective dates 2026-2030, professions they create",
    "demographic waves: aging, death care, childcare, licensed-trade shortages",
    "crypto & digital assets — neglected plumbing, small-buyer mandated records",
    "financial markets back/middle-office pain at the smallest firms",
    "how AI is changing industries — second-order needs (seat, not wrapper)",
    "industries NOT affected by AI — paperwork/records layer around physical work",
    "climate / physical-risk adaptation with a forcing date or insurance mechanism",
    "buyer registries nobody has mined: permits, rosters, dockets, grants",
]

# Plausible payer classes per payer-decision axis (seed data for stub backend).
PAYERS = {
    "avoid_fine_penalty": ["small CA special districts", "independent surface mines",
                           "small water systems", "licensed trades firms"],
    "pass_audit": ["independent physician practices", "SOC 2 audit-holding SaaS firms",
                   "small manufacturers", "community banks"],
    "win_keep_contract": ["small defense suppliers", "independent pharmacies",
                          "small logistics carriers"],
    "reduce_cost": ["food-truck operators", "small fleets", "independent restaurants"],
    "capture_revenue": ["independent hotels", "small wineries", "franchisees"],
    "meet_deadline_mandate": ["small public entities", "school districts",
                              "elder-care homes (RCFE)"],
    "defend_claim_dispute": ["design professionals", "independent insurance agencies",
                             "contractors"],
    "hire_retain": ["small staffing firms", "licensed-trade employers"],
}


def stub_candidates(session: int, domain: str, mechanisms: list[str],
                    payer_axes: list[str], rng: random.Random) -> list[Candidate]:
    """Combinatorial scaffolds: mechanism x payer-decision x angle.

    Names are descriptive, not researched. Every scaffold leaves incumbent /
    data / kill-test fields for the research step; the evaluator will kill
    scaffolds that stay blank — that is the funnel working, not a bug.
    """
    out = []
    combos = list(itertools.product(mechanisms, payer_axes))
    rng.shuffle(combos)
    for mech, payer_axis in combos[:6]:
        payer = rng.choice(PAYERS.get(payer_axis, ["small firms"]))
        angle = ANGLES[(session + len(out)) % len(ANGLES)]
        name = (f"{mech.replace('_', ' ')} for {payer} "
                f"({payer_axis.replace('_', ' ')})")
        out.append(Candidate(
            name=name, payer=payer,
            decision=f"{payer_axis.replace('_', ' ')} decision in {domain}",
            mechanism=mech, payer_decision=payer_axis,
            method="stub-combinatorial", session=session,
            repeat="monthly",
            notes=f"angle: {angle}. SCAFFOLD from stub backend — incumbent, "
                  f"free alternative, data source, aha, and kill test NOT yet "
                  f"researched; fill from research before presenting.",
        ))
    return out


def llm_candidates(backend: str, template: str, session: int, domain: str,
                   angle: str, cfg: dict) -> list[Candidate]:
    """Tier 1 / Tier 2: render a prompt template and call the LLM.

    Returns [] with a clear note when no key/endpoint is configured — never
    a fabricated candidate. Parsing of free-text LLM output into Candidate
    records is intentionally strict: only lines matching
    `NAME | PAYER | DECISION | PRICE | BUYERS | MECHANISM | PAYER_DECISION`
    become candidates; anything else is logged and dropped.
    """
    prompt = render_template(template, domain=domain, angle=angle,
                             n=cfg["sampler"]["vs_responses"],
                             p_threshold=cfg["sampler"]["vs_novelty_p"],
                             job="the recurring record-keeping job",
                             improving_param="speed of the decision",
                             worsening_param="audit defensibility",
                             obvious_idea="a better dashboard for the payer",
                             parent_a="(none)", parent_b="(none)",
                             candidates="(candidate pool goes here)",
                             rounds=cfg["sampler"]["elo_rounds"],
                             k=cfg["sampler"]["elo_k"],
                             start=cfg["sampler"]["elo_start"])
    if backend == "openai":
        key, url = os.environ.get("OPENAI_API_KEY"), "https://api.openai.com/v1/chat/completions"
        model = os.environ.get("OPENAI_MODEL", "gpt-5")
    elif backend == "anthropic":
        key, url = os.environ.get("ANTHROPIC_API_KEY"), "https://api.anthropic.com/v1/messages"
        model = os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-5")
    elif backend == "local":
        key = os.environ.get("OPENAI_API_KEY", "local")
        url = os.environ.get("OPENAI_BASE_URL", "http://localhost:8080/v1/chat/completions")
        model = os.environ.get("LOCAL_MODEL", "open-weight")
    else:
        raise ValueError(f"unknown backend {backend!r}")
    if backend in ("openai", "anthropic") and not os.environ.get(
            "OPENAI_API_KEY" if backend == "openai" else "ANTHROPIC_API_KEY"):
        print(f"[warn] {backend} backend requested but no API key in env — skipping LLM call")
        return []
    body = {"model": model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": cfg["sampler"]["temperature_tier1"]}
    body = sanitize_completion_params(model, body)
    if backend == "anthropic":
        body = {"model": model, "max_tokens": 4000,
                "messages": [{"role": "user", "content": prompt}]}
        headers = {"x-api-key": key, "anthropic-version": "2023-06-01"}
    else:
        headers = {"Authorization": f"Bearer {key}"}
    req = urllib.request.Request(url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", **headers})
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.load(resp)
    text = ""
    if backend == "anthropic":
        text = "".join(b.get("text", "") for b in data.get("content", []))
    else:
        text = data["choices"][0]["message"]["content"]
    rows, dropped = parse_llm_lines(text)
    for reason in dropped:
        print(f"[llm_parse] dropped {reason}")
    return [
        Candidate(
            name=r["name"],
            payer=r["payer"],
            decision=r["decision"],
            price_per_month=r["price_per_month"],
            buyers=r["buyers"],
            mechanism=r["mechanism"],
            payer_decision=r["payer_decision"],
            method=template,
            session=session,
        )
        for r in rows
    ]


def elo_tournament(cands: list[Candidate], results: dict, k: int = 32,
                   rounds: int = 3, seed: int = 0) -> list[Candidate]:
    """Pairwise Elo over gate-score 'debates'. A candidate that fails a hard
    gate in any debate is eliminated regardless of rating."""
    rng = random.Random(seed)
    alive = [c for c in cands if results[id(c)].passed]
    for c in alive:
        c.elo = 1500.0
    for _ in range(rounds):
        alive.sort(key=lambda c: c.elo)
        pairs = [(alive[i], alive[i + 1]) for i in range(0, len(alive) - 1, 2)]
        for a, b in pairs:
            # winner = higher gate score; tie broken deterministically
            wa = results[id(a)].score > results[id(b)].score or (
                results[id(a)].score == results[id(b)].score and
                hashlib.md5(a.name.encode()).hexdigest() < hashlib.md5(b.name.encode()).hexdigest())
            winner, loser = (a, b) if wa else (b, a)
            ea = 1 / (1 + 10 ** ((loser.elo - winner.elo) / 400))
            winner.elo += k * (1 - ea)
            loser.elo += k * (0 - (1 - ea))
    return sorted(alive, key=lambda c: -c.elo)


def cross_breed(a: Candidate, b: Candidate, session: int) -> Candidate:
    """Child inherits payer of A + mechanism/record of B (or vice versa)."""
    return Candidate(
        name=f"Cross-breed: {a.payer} x {b.mechanism.replace('_', ' ')}",
        payer=a.payer, decision=f"{a.decision} via {b.mechanism.replace('_', ' ')}",
        mechanism=b.mechanism, payer_decision=a.payer_decision,
        method="cross_breed", session=session, repeat="monthly",
        notes=f"parents: {a.name!r} (payer) + {b.name!r} (mechanism). "
              f"Kill-plus-improve child only if it is a NEW seat, not a bundle.")


def run_sessions(cfg: dict, sessions: int, domain: str, backend: str,
                 killed: KilledList, seed: int = 0):
    """Multi-session runner: generate -> dedup -> killed-block -> gate ->
    MAP-Elites. Returns (survivors, killed_log, archive, stats)."""
    from .archive import MapElites
    dedup = DedupMemory(cfg["dedup"]["embedding_cosine_threshold"],
                        cfg["dedup"]["near_duplicate_jaccard"])
    archive = MapElites(cfg["map_elites"]["mechanism_axis"],
                        cfg["map_elites"]["payer_decision_axis"])
    mome = MomeArchive()
    survivors, killed_log = [], []
    stats = {"generated": 0, "deduped": 0, "killed_list_blocked": 0, "gate_killed": 0}
    rng = random.Random(seed)
    bandit = DiscountedUCB(default_routing_arms(), gamma=0.95)
    prev_moqd = 0.0
    templates = ["vs", "vs_cot", "rd", "sit", "autotriz", "analogical", "memo", "coi",
                 "multi_persona", "provocateur"]
    mechs = cfg["map_elites"]["mechanism_axis"]
    payer_axes = cfg["map_elites"]["payer_decision_axis"]
    for s in range(sessions):
        session_arm = templates[s % len(templates)]
        if backend == "stub":
            session_arm = bandit.select()
            op = session_arm.split(":")[-1] if ":" in session_arm else templates[s % len(templates)]
            ctx = OperatorContext(session=s, domain=domain, angle=ANGLES[s % len(ANGLES)], cfg=cfg, rng=rng)
            cands = operator_generate(op, ctx, mechs, payer_axes)
            if not cands:
                cands = stub_candidates(s, domain, mechs, payer_axes, rng)
        else:
            tpl = templates[s % len(templates)]
            cands = llm_candidates(backend, tpl, s, domain, ANGLES[s % len(ANGLES)], cfg)
        stats["generated"] += len(cands)
        for cand in cands:
            dup, reason, _ = dedup.check(cand.text())
            if dup:
                stats["deduped"] += 1
                killed_log.append({"name": cand.name, "verdict": "DEDUP",
                                   "kill_reason": reason, "improved_version": "",
                                   "method": cand.method, "session": s})
                continue
            dedup.add(cand.text())
            km, kscore = killed.match(cand.text(), cfg["dedup"]["killed_jaccard"])
            if km:
                stats["killed_list_blocked"] += 1
                killed_log.append({"name": cand.name, "verdict": "KILLED-LIST",
                                   "kill_reason": f"Near-duplicate of killed/parked/survivor "
                                                  f"entry: {km['name']} (score {kscore:.2f}). "
                                                  f"Original: {km['kill_reason']}",
                                   "improved_version": "",
                                   "method": cand.method, "session": s})
                continue
            res = evaluate(cand, cfg["gates"], killed_match=None)
            if not res.passed:
                stats["gate_killed"] += 1
                killed_log.append({"name": cand.name, "verdict": "KILLED",
                                   "kill_reason": res.kill_reason,
                                   "improved_version": res.improved_version,
                                   "failed_gates": res.failed_gates,
                                   "method": cand.method, "session": s})
                # kill-plus-improve: the improved version re-enters as a child
                child = cross_breed(cand, cand, s)
                child.notes = res.improved_version
                killed_log[-1]["improved_child"] = child.name
                continue
            if cand.objectives is None:
                cand.objectives = stub_objectives_from_fitness(res.score)
            t_r, e_r = paired_renders(cand)
            if not cand.terse_render:
                cand.terse_render = t_r
            if not cand.elaborated_render:
                cand.elaborated_render = e_r
            archive.insert(cand, res.score)
            mome.insert(cand, res.score, map_key=archive.cell_key(cand))
            survivors.append({"candidate": cand, "score": res.score,
                              "method": cand.method, "session": s})
        if backend == "stub" and session_arm in bandit.stats:
            bandit.update(
                session_arm,
                reward_from_archive(mome.moqd_hypervolume() - prev_moqd),
            )
        prev_moqd = mome.moqd_hypervolume()
    # Elo ranking over survivors (gate-passing only; Elo never rescues kills)
    if survivors:
        pool = [s["candidate"] for s in survivors]
        ranked = run_paired_tournament(pool, rounds=max(2, cfg["sampler"]["elo_rounds"]), seed=seed)
        order = {id(c): i for i, c in enumerate(ranked)}
        survivors.sort(key=lambda s: order[id(s["candidate"])])
    stats["mome_occupants"] = mome.n_occupants()
    stats["moqd_hypervolume"] = mome.moqd_hypervolume()
    return survivors, killed_log, archive, stats
