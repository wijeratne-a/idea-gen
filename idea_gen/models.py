"""Candidate model + prompt-template loader."""
from __future__ import annotations

import os
from dataclasses import dataclass, field

PROMPT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "prompts")

TEMPLATES = ["vs", "vs_cot", "rd", "sit", "autotriz", "analogical", "memo",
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
