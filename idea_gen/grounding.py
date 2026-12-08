"""Rate-limited grounding tools (stdlib urllib). STAND-IN / bus wiring for Phase 1.

Without API keys or explicit enablement, every tool returns ``not_run`` or
``not_configured`` and does not crash. Keys are read ONLY from environment
variables — never logged, never committed.

FastMCP tool registration is optional (``fastmcp`` import guarded).
Stdio entry point: ``python -m idea_gen.grounding``
"""
from __future__ import annotations

import json
import os
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

USER_AGENT = os.environ.get(
    "IDEA_GEN_USER_AGENT",
    "idea-gen/0.1 (contact: none; https://github.com/wijeratne-a/idea-gen)",
)

_uspto_sem = threading.Semaphore(1)
_uspto_last_ts = 0.0
_uspto_lock = threading.Lock()
_USPTO_MIN_INTERVAL = 0.25  # 4 req/s cap

_edgar_last_ts = 0.0
_edgar_lock = threading.Lock()
_EDGAR_MIN_INTERVAL = 0.12

_s2_last_ts = 0.0
_s2_lock = threading.Lock()
_S2_MIN_INTERVAL = 1.0


def _env_key(name: str) -> str | None:
    val = os.environ.get(name, "").strip()
    return val or None


def _json_get(url: str, headers: dict[str, str] | None = None, timeout: float = 30.0) -> dict:
    req = urllib.request.Request(url, headers=headers or {})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def uspto_odp_search(query: str, limit: int = 5) -> dict[str, Any]:
    """USPTO Open Data Portal patent search (free key: USPTO_ODP_API_KEY)."""
    key = _env_key("USPTO_ODP_API_KEY")
    if not key:
        return {"status": "not_configured", "source": "uspto_odp", "reason": "USPTO_ODP_API_KEY unset"}
    global _uspto_last_ts
    with _uspto_sem:
        with _uspto_lock:
            now = time.monotonic()
            wait = _USPTO_MIN_INTERVAL - (now - _uspto_last_ts)
            if wait > 0:
                time.sleep(wait)
            _uspto_last_ts = time.monotonic()
        q = urllib.parse.quote(query)
        url = (
            f"https://api.uspto.gov/api/v1/patent/applications/search"
            f"?q={q}&rows={int(limit)}"
        )
        try:
            data = _json_get(url, headers={"X-API-KEY": key, "User-Agent": USER_AGENT})
            return {"status": "ok", "source": "uspto_odp", "query": query, "raw": data}
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
            return {"status": "error", "source": "uspto_odp", "error": type(e).__name__}


def sec_edgar_company_search(company: str) -> dict[str, Any]:
    """SEC EDGAR full-text search (no key; mandatory User-Agent)."""
    global _edgar_last_ts
    with _edgar_lock:
        now = time.monotonic()
        wait = _EDGAR_MIN_INTERVAL - (now - _edgar_last_ts)
        if wait > 0:
            time.sleep(wait)
        _edgar_last_ts = time.monotonic()
    q = urllib.parse.quote(company)
    url = f"https://efts.sec.gov/LATEST/search-index?q={q}"
    try:
        data = _json_get(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
        return {"status": "ok", "source": "sec_edgar", "company": company, "raw": data}
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
        return {"status": "error", "source": "sec_edgar", "error": type(e).__name__}


def openalex_works_search(query: str, per_page: int = 5) -> dict[str, Any]:
    """OpenAlex works search (OPENALEX_API_KEY mandatory for production)."""
    key = _env_key("OPENALEX_API_KEY")
    if not key:
        return {
            "status": "not_configured",
            "source": "openalex",
            "reason": "OPENALEX_API_KEY unset (keyless calls are test-only per MASTER_PLAN §7)",
        }
    q = urllib.parse.quote(query)
    url = f"https://api.openalex.org/works?search={q}&per_page={int(per_page)}"
    try:
        data = _json_get(url, headers={"Authorization": f"Bearer {key}", "User-Agent": USER_AGENT})
        return {"status": "ok", "source": "openalex", "query": query, "raw": data}
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
        return {"status": "error", "source": "openalex", "error": type(e).__name__}


def semantic_scholar_papers_batch(paper_ids: list[str]) -> dict[str, Any]:
    """Semantic Scholar graph API batch (up to 500 IDs/call, 1 req/s)."""
    if not paper_ids:
        return {"status": "not_run", "source": "semantic_scholar", "reason": "empty paper_ids"}
    if len(paper_ids) > 500:
        return {"status": "error", "source": "semantic_scholar", "reason": "max 500 ids per call"}
    global _s2_last_ts
    with _s2_lock:
        now = time.monotonic()
        wait = _S2_MIN_INTERVAL - (now - _s2_last_ts)
        if wait > 0:
            time.sleep(wait)
        _s2_last_ts = time.monotonic()
    key = _env_key("SEMANTIC_SCHOLAR_API_KEY")
    if not key:
        return {
            "status": "not_configured",
            "source": "semantic_scholar",
            "reason": "SEMANTIC_SCHOLAR_API_KEY unset",
        }
    ids = ",".join(urllib.parse.quote(pid) for pid in paper_ids)
    url = f"https://api.semanticscholar.org/graph/v1/paper/batch?fields=title,year&ids={ids}"
    headers = {"User-Agent": USER_AGENT}
    if key:
        headers["x-api-key"] = key
    try:
        data = _json_get(url, headers=headers)
        return {"status": "ok", "source": "semantic_scholar", "count": len(paper_ids), "raw": data}
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
        return {"status": "error", "source": "semantic_scholar", "error": type(e).__name__}


def exa_search(query: str, num_results: int = 5) -> dict[str, Any]:
    """Exa 3.0 neural search (EXA_API_KEY)."""
    key = _env_key("EXA_API_KEY")
    if not key:
        return {"status": "not_configured", "source": "exa", "reason": "EXA_API_KEY unset"}
    payload = json.dumps({"query": query, "numResults": int(num_results), "type": "auto"}).encode()
    req = urllib.request.Request(
        "https://api.exa.ai/search",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "x-api-key": key,
            "User-Agent": USER_AGENT,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return {"status": "ok", "source": "exa", "query": query, "raw": data}
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
        return {"status": "error", "source": "exa", "error": type(e).__name__}


GROUNDING_TOOLS = {
    "uspto_odp_search": uspto_odp_search,
    "sec_edgar_company_search": sec_edgar_company_search,
    "openalex_works_search": openalex_works_search,
    "semantic_scholar_papers_batch": semantic_scholar_papers_batch,
    "exa_search": exa_search,
}


def _register_fastmcp() -> Any | None:
    try:
        from fastmcp import FastMCP  # type: ignore
    except ImportError:
        return None
    mcp = FastMCP("idea-gen-grounding")

    @mcp.tool()
    def uspto_odp_search_tool(query: str, limit: int = 5) -> dict:
        return uspto_odp_search(query, limit)

    @mcp.tool()
    def sec_edgar_company_search_tool(company: str) -> dict:
        return sec_edgar_company_search(company)

    @mcp.tool()
    def openalex_works_search_tool(query: str, per_page: int = 5) -> dict:
        return openalex_works_search(query, per_page)

    @mcp.tool()
    def semantic_scholar_papers_batch_tool(paper_ids: list[str]) -> dict:
        return semantic_scholar_papers_batch(paper_ids)

    @mcp.tool()
    def exa_search_tool(query: str, num_results: int = 5) -> dict:
        return exa_search(query, num_results)

    return mcp


def main() -> None:
    mcp = _register_fastmcp()
    if mcp is None:
        print(
            json.dumps(
                {
                    "status": "not_configured",
                    "reason": "fastmcp not installed; import idea_gen.grounding functions directly",
                }
            ),
            flush=True,
        )
        return
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()