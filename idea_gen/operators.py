"""Divergence operators — VS, RD, AutoTRIZ, SIT, Chain-of-Ideas (CoI).

Matrix lookup for AutoTRIZ is deterministic JSON only; the LLM never invents principles.
"""
from __future__ import annotations

import hashlib
import json
import os
import random
from dataclasses import dataclass

from .models import Candidate, render_template

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_TRIZ_PATH = os.path.join(_ROOT, "data", "triz_matrix.json")
_TRIZ_CACHE: dict | None = None

SIT_TEMPLATES = (
    "subtraction",
    "multiplication",
    "division",
    "task_unification",
    "attribute_dependency",
)


def load_triz_matrix(path: str | None = None) -> dict:
    global _TRIZ_CACHE
    if _TRIZ_CACHE is not None and path is None:
        return _TRIZ_CACHE
    p = path or _TRIZ_PATH
    with open(p, encoding="utf-8") as f:
        data = json.load(f)
    n_rows = len(data["matrix"])
    n_cols = len(data["matrix"][0]) if n_rows else 0
    if n_rows != 39 or n_cols != 40:
        raise ValueError(f"expected 39x40 matrix, got {n_rows}x{n_cols}")
    if path is None:
        _TRIZ_CACHE = data
    return data


def triz_lookup(improving: int, worsening: int, path: str | None = None) -> list[int]:
    """Deterministic principle IDs for (improving, worsening) parameter indices."""
    data = load_triz_matrix(path)
    i = int(improving) % 39
    j = int(worsening) % 40
    principles = data["matrix"][i][j]
    return list(principles)


def _angle_hash(seed: str) -> random.Random:
    h = hashlib.sha256(seed.encode()).hexdigest()
    return random.Random(int(h[:16], 16))


@dataclass
class OperatorContext:
    session: int
    domain: str
    angle: str
    cfg: dict
    rng: random.Random


def verbalized_sampling_stub(
    ctx: OperatorContext,
    mechanisms: list[str],
    payer_axes: list[str],
    n: int | None = None,
) -> list[Candidate]:
    """VS tail: keep scaffold variants whose hash bucket falls below p_threshold."""
    n = n or int(ctx.cfg["sampler"]["vs_responses"])
    p_thr = float(ctx.cfg["sampler"]["vs_novelty_p"])
    out: list[Candidate] = []
    for k in range(n * 3):
        if len(out) >= n:
            break
        mech = ctx.rng.choice(mechanisms)
        payer_axis = ctx.rng.choice(payer_axes)
        bucket = int(hashlib.md5(f"vs:{ctx.session}:{k}:{mech}".encode()).hexdigest()[:8], 16)
        p_novel = (bucket % 10000) / 10000.0
        if p_novel >= p_thr:
            continue
        name = f"VS-{k}: {mech.replace('_', ' ')} / {payer_axis.replace('_', ' ')}"
        out.append(
            Candidate(
                name=name,
                payer=f"enumerable payer ({payer_axis})",
                decision=f"VS tail seat in {ctx.domain}",
                mechanism=mech,
                payer_decision=payer_axis,
                method="vs",
                session=ctx.session,
                repeat="monthly",
                notes=f"VS p_novel={p_novel:.4f} < {p_thr}; angle: {ctx.angle}",
            )
        )
    return out


def recoding_decoding_stub(ctx: OperatorContext, base: Candidate) -> Candidate:
    """RD: priming phrase + diverting token at idea boundary."""
    primes = ("regulatory lag", "custody gap", "silent penalty", "record debt")
    divert = ("∴", "※", "⟂", "◈")
    prime = primes[ctx.session % len(primes)]
    tok = divert[len(base.name) % len(divert)]
    return Candidate(
        name=f"RD {tok} {base.name[:40]}",
        payer=base.payer or f"payer via {prime}",
        decision=base.decision or f"RD-boundary decision ({prime})",
        mechanism=base.mechanism or "record_custody_seat",
        payer_decision=base.payer_decision or "pass_audit",
        method="rd",
        session=ctx.session,
        repeat=base.repeat or "monthly",
        notes=f"RD prime={prime!r} divert={tok!r}",
    )


def autotriz_candidates(
    ctx: OperatorContext,
    improving: int = 9,
    worsening: int = 3,
) -> list[Candidate]:
    principles = triz_lookup(improving, worsening)
    out = []
    for idx, pr in enumerate(principles[:3]):
        out.append(
            Candidate(
                name=f"AutoTRIZ P{pr} ({improving}→{worsening})",
                payer=f"payer resolving param {improving} vs {worsening}",
                decision=f"apply TRIZ principle {pr} in {ctx.domain}",
                mechanism="registry_attestation",
                payer_decision="meet_deadline_mandate",
                method="autotriz",
                session=ctx.session,
                contradiction_or_inversion=f"improve {improving} worsens {worsening}",
                notes=f"principles lookup only: {principles}; applied #{idx+1}",
            )
        )
    return out


def sit_candidates(ctx: OperatorContext, job: str = "compliance record") -> list[Candidate]:
    out = []
    for tpl in SIT_TEMPLATES:
        out.append(
            Candidate(
                name=f"SIT {tpl}: {ctx.domain[:30]}",
                payer=f"payer for {job}",
                decision=f"{tpl.replace('_', ' ')} on {job}",
                mechanism="compliance_filing_seat",
                payer_decision="pass_audit",
                method="sit",
                session=ctx.session,
                notes=f"SIT template={tpl}; angle={ctx.angle}",
            )
        )
    return out


def coi_literature_chain_stub(
    ctx: OperatorContext,
    chain: list[str] | None = None,
) -> list[Candidate]:
    """Forward/backward citation chain — works with stub paper titles."""
    if chain is None:
        chain = [
            "Mandated records without owners (2019)",
            "Custody liability in special districts (2021)",
            "Insurance filings as product surface (2024)",
        ]
    out = []
    for i, title in enumerate(chain):
        child_rng = _angle_hash(f"coi:{ctx.session}:{title}")
        mech = child_rng.choice(
            ["record_custody_seat", "evidence_audit_file", "registry_attestation"]
        )
        out.append(
            Candidate(
                name=f"CoI step {i+1}: {title[:50]}",
                payer="literature-chain payer",
                decision=f"chain link {i+1} → operational seat",
                mechanism=mech,
                payer_decision="avoid_fine_penalty",
                method="coi",
                session=ctx.session,
                notes=f"CoI chain={chain!r}",
            )
        )
    return out


def render_operator_prompt(operator: str, **kwargs) -> str:
    """Render prompts/ template when present."""
    name = operator if operator in ("vs", "vs_cot", "rd", "sit", "autotriz", "coi") else operator
    if name == "coi" and not os.path.isfile(os.path.join(_ROOT, "prompts", "coi.md")):
        return ""
    try:
        return render_template(name, **kwargs)
    except FileNotFoundError:
        return ""


def operator_generate(
    operator: str,
    ctx: OperatorContext,
    mechanisms: list[str],
    payer_axes: list[str],
    base: Candidate | None = None,
) -> list[Candidate]:
    op = operator.replace("-", "_").lower()
    if op in ("vs", "vs_cot"):
        return verbalized_sampling_stub(ctx, mechanisms, payer_axes)
    if op == "rd":
        b = base or Candidate(name="rd-seed", mechanism=mechanisms[0], payer_decision=payer_axes[0])
        return [recoding_decoding_stub(ctx, b)]
    if op == "autotriz":
        imp = ctx.session % 39
        wor = (ctx.session * 7 + 3) % 40
        return autotriz_candidates(ctx, imp, wor)
    if op == "sit":
        return sit_candidates(ctx)
    if op == "coi":
        return coi_literature_chain_stub(ctx)
    return []