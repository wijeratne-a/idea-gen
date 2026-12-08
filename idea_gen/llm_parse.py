"""Strict pipe-line parser for LLM idea output.

Only lines with exactly seven fields:
  NAME | PAYER | DECISION | PRICE | BUYERS | MECHANISM | PAYER_DECISION
become candidates. Everything else is dropped and described in ``dropped``.
"""
from __future__ import annotations

import re

_PIPE_RE = re.compile(r"^([^|]+)\|([^|]+)\|([^|]+)\|([^|]+)\|([^|]+)\|([^|]+)\|([^|]+)\s*$")


def _parse_price(raw: str) -> float | None:
    s = raw.strip().replace(",", "").replace("$", "")
    if not s:
        return None
    try:
        v = float(s)
    except ValueError:
        return None
    if v <= 0:
        return None
    return v


def _parse_buyers(raw: str) -> int | None:
    s = raw.strip().replace(",", "")
    if not s:
        return None
    try:
        v = int(float(s))
    except ValueError:
        return None
    if v <= 0:
        return None
    return v


def parse_pipe_candidates(text: str) -> tuple[list[dict], list[str]]:
    """Parse ``text`` into candidate field dicts and dropped-line reasons."""
    out: list[dict] = []
    dropped: list[str] = []
    for lineno, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = _PIPE_RE.match(line)
        if not m:
            dropped.append(f"line {lineno}: not exactly 7 pipe fields")
            continue
        name, payer, decision, price_s, buyers_s, mechanism, payer_decision = (
            p.strip() for p in m.groups()
        )
        if not all([name, payer, decision, mechanism, payer_decision]):
            dropped.append(f"line {lineno}: empty required text field")
            continue
        price = _parse_price(price_s)
        if price is None:
            dropped.append(f"line {lineno}: invalid PRICE {price_s!r}")
            continue
        buyers = _parse_buyers(buyers_s)
        if buyers is None:
            dropped.append(f"line {lineno}: invalid BUYERS {buyers_s!r}")
            continue
        out.append({
            "name": name,
            "payer": payer,
            "decision": decision,
            "price_per_month": price,
            "buyers": buyers,
            "mechanism": mechanism,
            "payer_decision": payer_decision,
        })
    return out, dropped