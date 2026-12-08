"""Candidate model + prompt-template loader."""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from idea_gen.schemas import GroundedClaim, VentureObjectives

PROMPT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "prompts")

TEMPLATES = ["vs", "vs_cot", "rd", "sit", "autotriz", "analogical", "memo", "coi",
             "multi_persona", "cross_breed", "elo_tournament", "provocateur"]


@dataclass
class Candidate:
    name: str
    payer: str = ""
    decision: str = ""
    price_per_month: float | None = None
    buyers: int | None = None
    repeat: str = ""          # e.g. "monthly", "annual", "per-event"
    incumbent: str = ""
    free_alternative: str = ""
    data_source: str = ""
    aha: str = ""
    mechanism: str = ""       # MAP-Elites mechanism axis value
    payer_decision: str = ""  # MAP-Elites payer-decision axis value
    method: str = ""          # generating template, e.g. "vs", "sit"
    session: int = 0
    tam_usd: float | None = None
    kill_test: str = ""
    notes: str = ""
    elo: float = 1500.0
    # Phase 1 genome extensions (MASTER_PLAN §5) — existing fields above are unchanged.
    terse_render: str = ""
    elaborated_render: str = ""
    core_mechanism: str = ""
    contradiction_or_inversion: str = ""
    target_icp_and_buyer: str = ""
    unit_economics_model: str = ""
    claims: list[Any] = field(default_factory=list)
    behavior_embedding: list[float] | None = None
    cvt_cell_id: int | None = None
    objectives: Any = None  # VentureObjectives when set via schemas
    openskill_mu: float = 25.0
    openskill_sigma: float = 8.333
    conformal_exec_score: float | None = None

    def text(self) -> str:
        return " ".join([self.name, self.payer, self.decision, self.aha,
                         self.mechanism, self.payer_decision, self.incumbent])

    def tam(self) -> float | None:
        if self.tam_usd is not None:
            return self.tam_usd
        if self.price_per_month is not None and self.buyers:
            return self.price_per_month * 12 * self.buyers
        return None


def load_template(name: str) -> str:
    path = os.path.join(PROMPT_DIR, f"{name}.md")
    with open(path, encoding="utf-8") as f:
        return f.read()


def render_template(name: str, **kwargs) -> str:
    """Render a prompt template; missing placeholders are left visible."""
    tpl = load_template(name)
    for k, v in kwargs.items():
        tpl = tpl.replace("{" + k + "}", str(v))
    return tpl
