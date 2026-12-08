"""LangGraph + LiteLLM router with late-2026 parameter-stripping registry.

Alias target in MASTER_PLAN: src/ideation/inference/router.py

langgraph and litellm are optional: stdlib smoke paths must import this module
without them installed.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

try:
    import litellm  # type: ignore

    LITELLM_AVAILABLE = True
except ImportError:
    litellm = None  # type: ignore
    LITELLM_AVAILABLE = False

try:
    import langgraph  # type: ignore

    LANGGRAPH_AVAILABLE = True
except ImportError:
    langgraph = None  # type: ignore
    LANGGRAPH_AVAILABLE = False

ROUTER_OPTIONAL_AVAILABLE = LITELLM_AVAILABLE and LANGGRAPH_AVAILABLE

STRIP_KEYS = frozenset({"temperature", "top_p", "top_k"})

# Locked cloud / reasoning families — strip non-default sampling knobs only.
# logit_bias is intentionally NOT stripped (partially verified per MASTER_PLAN §7).
_LOCKED_PATTERNS: list[re.Pattern[str]] = [
  re.compile(r"claude-opus-4-7", re.I),
  re.compile(r"claude-opus-5", re.I),
  re.compile(r"claude-sonnet-5", re.I),
  re.compile(r"claude-fable-5", re.I),
  re.compile(r"gpt-[56]", re.I),
  re.compile(r"o[134]", re.I),
  re.compile(r"gemini-3\.[56]", re.I),
  re.compile(r"gemini-3\.5", re.I),
]


def model_strips_sampling(model: str) -> bool:
    """True when temperature/top_p/top_k must not be sent to this model."""
    m = model or ""
    return any(p.search(m) for p in _LOCKED_PATTERNS)


@dataclass
class CapabilityRegistry:
    """Per-model capability flags for request sanitization."""

    strip_temperature_top_p_top_k: bool = False

    @classmethod
    def for_model(cls, model: str) -> CapabilityRegistry:
        return cls(strip_temperature_top_p_top_k=model_strips_sampling(model))


def sanitize_completion_params(model: str, params: dict[str, Any]) -> dict[str, Any]:
    """Return a copy of params with forbidden keys removed for locked models."""
    out = dict(params)
    reg = CapabilityRegistry.for_model(model)
    if reg.strip_temperature_top_p_top_k:
        for k in STRIP_KEYS:
            out.pop(k, None)
    return out


@dataclass
class RouterState:
    """Minimal LangGraph-shaped state for divergence routing."""

    messages: list[dict[str, str]] = field(default_factory=list)
    model: str = "stub"
    operator: str = "vs"
    last_response: str = ""


def build_router_graph():
    """Compile a trivial single-node graph when langgraph is installed."""
    if not LANGGRAPH_AVAILABLE:
        return None

    from langgraph.graph import END, StateGraph  # type: ignore

    def passthrough(state: RouterState) -> RouterState:
        return state

    g = StateGraph(RouterState)
    g.add_node("route", passthrough)
    g.set_entry_point("route")
    g.add_edge("route", END)
    return g.compile()


def completion(
    model: str,
    messages: list[dict[str, str]],
    *,
    api_base: str | None = None,
    **kwargs: Any,
) -> dict[str, Any]:
    """LiteLLM completion when available; otherwise a clear not_available stub."""
    if not LITELLM_AVAILABLE:
        return {
            "status": "not_available",
            "reason": "litellm is not installed (optional extra)",
            "model": model,
        }
    safe = sanitize_completion_params(model, kwargs)
    call_kw: dict[str, Any] = {"model": model, "messages": messages, **safe}
    if api_base:
        call_kw["api_base"] = api_base
    resp = litellm.completion(**call_kw)
    text = ""
    try:
        text = resp.choices[0].message.content or ""
    except Exception:
        pass
    return {"status": "ok", "text": text, "raw": resp}


def router_info() -> dict[str, Any]:
    return {
        "litellm_available": LITELLM_AVAILABLE,
        "langgraph_available": LANGGRAPH_AVAILABLE,
        "router_optional_available": ROUTER_OPTIONAL_AVAILABLE,
    }