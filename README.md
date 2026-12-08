# Idea-Generation Pipeline

Payer-first, gate-checked, MAP-Elites idea generation. Built 2026-12-07/08.
Governing plan: [`MASTER_PLAN.md`](MASTER_PLAN.md). Agent invariants: [`AGENTS.md`](AGENTS.md).

No FishAI work, no Teledyne data, no `fishai` / `aquatic-globe` repos.

## Phase 1 layout (foundation)

| path | what it does |
|---|---|
| `pyproject.toml` | **uv-compatible** project metadata; **zero required runtime deps** |
| `AGENTS.md` | Universal invariants (Grok terminal CLI reads this) |
| `.cursor/rules/*.mdc` | Path-scoped Cursor Desktop rules |
| `.cursor/mcp.json` | Local grounding MCP via `uv run python -m idea_gen.grounding` |
| `idea_gen/schemas.py` | `IdeaGenome`, `GroundedClaim`, `VentureObjectives` (stdlib dataclasses; Pydantic v2 in Phase 2) |
| `idea_gen/vector_store.py` | **STAND-IN** sqlite3 + FTS5 hybrid store (`vector_store.backend: sqlite_standin`) |
| `idea_gen/grounding.py` | Rate-limited USPTO / SEC / OpenAlex / S2 / Exa tools (`not_run` / `not_configured` without keys) |
| `idea_gen/centroids.py` | **STAND-IN** k-means CVT centroids over killed-list + stub TF-IDF → `data/centroids.json` |
| `idea_gen/self_improve.py` | §4 self-improve loop (diagnose → one edit → A/B → stop rules) |
| `config.yaml` | gates, dedup, MAP-Elites, `vector_store`, `centroids` |

**uv vs stdlib (v0):** The pipeline runs with **Python 3.11+ stdlib only**. `pyproject.toml` exists so editors and MCP can use `uv run` with optional `dev` / `mcp` extras (`ruff`, `pyright`, `pytest`, `fastmcp`). Nothing in `pip install` is required for `python3 -m idea_gen run` or the test suite.

## Rules baked in

- Gates from `~/AGENTS.md` (10 gates, hard fail kills). **$50M+ is NOT a kill gate**; the $3M/yr floor is from `LOOP_BRIEF.md`.
- Kill-plus-improve: every kill logs a 1-sentence kill reason AND an improved version.
- Killed list (`data/killed.json`, **140 entries**) — do not shrink or edit to force passes.
- Verification is NEVER faked: hooks return `not_run` / `not_configured` until wired (`idea_gen/verification.py`).

## Core v0 modules

| path | what it does |
|---|---|
| `config.yaml` | gates, killed-list path, MAP-Elites axes, sampler settings |
| `prompts/` | VS, VS-CoT, RD, SIT, AutoTRIZ, Analogical, MeMo, multi-persona, cross-breed, Elo tournament, provocateur templates |
| `idea_gen/config.py` | stdlib-only YAML-subset loader |
| `idea_gen/models.py` | `Candidate` record + Phase 1 genome fields + template rendering |
| `idea_gen/dedup.py` | exact / near-duplicate / TF-IDF cosine (0.95) + killed-list block |
| `idea_gen/archive.py` | MAP-Elites grid, QD-Score; JSON + SQLite |
| `idea_gen/evaluator.py` | 10-gate checker + kill-plus-improve logger |
| `idea_gen/llm_parse.py` | strict `NAME \| PAYER \| …` line parser for LLM backends |
| `idea_gen/generators.py` | multi-session runner, stub backend, LLM backends, Elo tournament, cross-breed |
| `idea_gen/verification.py` | stubs: patent/prior-art RAG, unit-economics, prepay-test tracker |
| `idea_gen/__main__.py` | CLI |
| `tests/test_pipeline.py` | smoke tests (PR #1 regression suite) |
| `tests/test_phase1.py` | Phase 1 schemas, grounding, vector store, centroids, self-improve |

## Run

```bash
cd idea-gen
python3 -m idea_gen run --sessions 5 --domain any --out runs/<date>/
python3 tests/test_pipeline.py
python3 tests/test_phase1.py
python3 -m idea_gen.self_improve --dry-run
```

Default backend is `stub`: deterministic scaffolds that leave incumbent / data / kill-test blank, so gates kill most candidates — diagnose 0-survivor stub runs as **missing data**, not bad ideas (`idea_gen/self_improve.py`).

## Grounding tools (Phase 1)

Import directly (no keys → no network):

```bash
python3 -c "from idea_gen.grounding import uspto_odp_search; print(uspto_odp_search('seal'))"
```

Environment variables (never commit): `USPTO_ODP_API_KEY`, `OPENALEX_API_KEY`, `SEMANTIC_SCHOLAR_API_KEY`, `EXA_API_KEY`. SEC EDGAR needs only `IDEA_GEN_USER_AGENT` (set a contact string) when you choose to call live EDGAR.

MCP (optional, requires `uv sync --extra mcp` or `pip install fastmcp`):

```bash
uv run python -m idea_gen.grounding
```

Without `uv`, use `python3 -m idea_gen.grounding` (stdio server only when `fastmcp` is installed).

## Stand-ins (clearly labelled)

| component | Phase 1 stand-in | Production swap |
|---|---|---|
| Vector store | sqlite3 + FTS5 in `data/vector_store.sqlite` | `vector_store.backend: qdrant` (Phase 2) |
| Centroids | k-means on killed-list stub embeddings (`data/centroids.json`, `"stand_in": true`) | pyribs + patent/startup corpus |
| Embeddings in dedup | TF-IDF cosine | Voyage / Qwen3-Embedding (Phase 2) |

## Tier 1 — commercial APIs only

```bash
export OPENAI_API_KEY=...        # or ANTHROPIC_API_KEY=...
python3 -m idea_gen run --sessions 5 --domain any --backend openai --out runs/<date>/
```

LLM output is parsed strictly via `idea_gen/llm_parse.py` — non-conforming lines are dropped.

## Tier 2 — open-weight (local Track A)

Sampling (DRY, EES, XTC, temperature 1.0–1.3) is server-side only; do not send temperature to locked cloud models.

## GitHub

https://github.com/wijeratne-a/idea-gen (branch `main`).