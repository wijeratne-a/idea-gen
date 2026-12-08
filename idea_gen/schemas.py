"""IdeaGenome / GroundedClaim / VentureObjectives (stdlib dataclasses).

Phase 1 uses dataclasses only — zero new runtime dependencies.
Pydantic v2 migration is planned for Phase 2.
"""
from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

CLAIM_TYPES = frozenset({
    "prior_art_gap",
    "scientific_mechanism",
    "market_size",
    "regulatory",
    "unit_economics",
})
SOURCE_SYSTEMS = frozenset({
    "uspto_odp",
    "bigquery_patents",
    "openalex",
    "semantic_scholar",
    "sec_edgar",
    "fred",
    "exa",
    "hn_github",
})
VERIFICATION_STATUSES = frozenset({"verified", "contradicted", "unverified"})

TERSE_RENDER_MAX_CHARS = 900
ELABORATED_RENDER_MAX_CHARS = 3500

OBJECTIVE_FIELDS = (
    "novelty_distance",
    "bayesian_surprise",
    "technical_feasibility",
    "economic_viability",
    "defensibility_moat",
)


def _utc_now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


@dataclass
class GroundedClaim:
    claim_text: str
    claim_type: str
    source_system: str
    source_id: str = ""
    retrieved_at: str = ""
    verification_status: str = "unverified"

    def __post_init__(self) -> None:
        if self.claim_type not in CLAIM_TYPES:
            raise ValueError(f"invalid claim_type {self.claim_type!r}")
        if self.source_system not in SOURCE_SYSTEMS:
            raise ValueError(f"invalid source_system {self.source_system!r}")
        if self.verification_status not in VERIFICATION_STATUSES:
            raise ValueError(f"invalid verification_status {self.verification_status!r}")


@dataclass
class VentureObjectives:
    """Multi-objective vector — never scalarise before DPP / qVS."""

    novelty_distance: float = 0.0
    bayesian_surprise: float = 0.0
    technical_feasibility: float = 0.0
    economic_viability: float = 0.0
    defensibility_moat: float = 0.0

    def __post_init__(self) -> None:
        for name in OBJECTIVE_FIELDS:
            v = getattr(self, name)
            if not isinstance(v, (int, float)) or v < 0.0 or v > 1.0:
                raise ValueError(f"{name} must be in [0, 1], got {v!r}")

    def as_vector(self) -> tuple[float, ...]:
        return tuple(getattr(self, n) for n in OBJECTIVE_FIELDS)


@dataclass
class IdeaGenome:
    idea_id: str
    island_id: str
    parent_ids: list[str]
    operator_arm: str
    title: str
    terse_render: str
    elaborated_render: str
    core_mechanism: str
    contradiction_or_inversion: str
    target_icp_and_buyer: str
    unit_economics_model: str
    claims: list[GroundedClaim] = field(default_factory=list)
    behavior_embedding: list[float] | None = None
    cvt_cell_id: int | None = None
    objectives: VentureObjectives = field(default_factory=VentureObjectives)
    openskill_mu: float = 25.0
    openskill_sigma: float = 8.333
    conformal_exec_score: float | None = None

    def __post_init__(self) -> None:
        if len(self.terse_render) > TERSE_RENDER_MAX_CHARS:
            raise ValueError(
                f"terse_render exceeds {TERSE_RENDER_MAX_CHARS} chars ({len(self.terse_render)})"
            )
        if len(self.elaborated_render) > ELABORATED_RENDER_MAX_CHARS:
            raise ValueError(
                f"elaborated_render exceeds {ELABORATED_RENDER_MAX_CHARS} chars "
                f"({len(self.elaborated_render)})"
            )

    @classmethod
    def from_candidate(cls, c: Any, **overrides: Any) -> IdeaGenome:
        """Build IdeaGenome from idea_gen.models.Candidate (duck-typed)."""
        title = getattr(c, "name", "") or ""
        parent_ids = list(overrides.pop("parent_ids", []))
        operator_arm = overrides.pop("operator_arm", getattr(c, "method", "") or "stub:unknown")
        island_id = overrides.pop("island_id", "island-0")
        idea_id = overrides.pop("idea_id", str(uuid.uuid4()))
        claims = list(overrides.pop("claims", getattr(c, "claims", []) or []))
        if claims and not isinstance(claims[0], GroundedClaim):
            claims = [GroundedClaim(**x) if isinstance(x, dict) else x for x in claims]  # type: ignore
        objectives = overrides.pop("objectives", getattr(c, "objectives", None))
        if objectives is None:
            objectives = VentureObjectives()
        elif isinstance(objectives, dict):
            objectives = VentureObjectives(**objectives)
        terse = overrides.pop("terse_render", getattr(c, "terse_render", "") or title[:TERSE_RENDER_MAX_CHARS])
        elaborated = overrides.pop(
            "elaborated_render",
            getattr(c, "elaborated_render", "") or c.text()[:ELABORATED_RENDER_MAX_CHARS],
        )
        return cls(
            idea_id=idea_id,
            island_id=island_id,
            parent_ids=parent_ids,
            operator_arm=operator_arm,
            title=title,
            terse_render=terse,
            elaborated_render=elaborated,
            core_mechanism=overrides.pop(
                "core_mechanism", getattr(c, "core_mechanism", "") or getattr(c, "mechanism", "")
            ),
            contradiction_or_inversion=overrides.pop(
                "contradiction_or_inversion", getattr(c, "contradiction_or_inversion", "")
            ),
            target_icp_and_buyer=overrides.pop(
                "target_icp_and_buyer",
                getattr(c, "target_icp_and_buyer", "")
                or f"{getattr(c, 'payer', '')} / {getattr(c, 'decision', '')}".strip(" /"),
            ),
            unit_economics_model=overrides.pop(
                "unit_economics_model", getattr(c, "unit_economics_model", "")
            ),
            claims=claims,
            behavior_embedding=overrides.pop(
                "behavior_embedding", getattr(c, "behavior_embedding", None)
            ),
            cvt_cell_id=overrides.pop("cvt_cell_id", getattr(c, "cvt_cell_id", None)),
            objectives=objectives,
            openskill_mu=overrides.pop("openskill_mu", getattr(c, "openskill_mu", 25.0)),
            openskill_sigma=overrides.pop("openskill_sigma", getattr(c, "openskill_sigma", 8.333)),
            conformal_exec_score=overrides.pop(
                "conformal_exec_score", getattr(c, "conformal_exec_score", None)
            ),
        )

    def to_candidate_kwargs(self) -> dict[str, Any]:
        """Keyword args to merge onto a new Candidate (preserves v0 fields)."""
        return {
            "name": self.title,
            "mechanism": self.core_mechanism,
            "terse_render": self.terse_render,
            "elaborated_render": self.elaborated_render,
            "core_mechanism": self.core_mechanism,
            "contradiction_or_inversion": self.contradiction_or_inversion,
            "target_icp_and_buyer": self.target_icp_and_buyer,
            "unit_economics_model": self.unit_economics_model,
            "claims": self.claims,
            "behavior_embedding": self.behavior_embedding,
            "cvt_cell_id": self.cvt_cell_id,
            "objectives": self.objectives,
            "openskill_mu": self.openskill_mu,
            "openskill_sigma": self.openskill_sigma,
            "conformal_exec_score": self.conformal_exec_score,
        }