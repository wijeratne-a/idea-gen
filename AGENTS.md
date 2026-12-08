# idea-gen — agent invariants

Governing plan: `MASTER_PLAN.md` (do not edit in agent PRs unless explicitly asked).

## Universal invariants

- **$0 spend** on this repo by default: stub / free tiers / local only. No paid APIs, GPU rentals, or new paid dependencies without an explicit cost check and human approval.
- **No secrets** in code, commits, or logs. API keys only via environment variables at runtime (`${env:VAR}` in MCP config).
- **Never pass `temperature`, `top_p`, or `top_k`** to locked cloud reasoning models (Claude 4.7+/5.x, OpenAI o-series / GPT-5+, Gemini 3.5+). Sampling controls belong on Track A local open-weight inference only.
- **Pairwise tournaments** MUST use Paired Rendering (terse + elaborated) and position swaps before Bradley–Terry / OpenSkill updates.
- **Never scalarise objectives** before DPP / qVS. Keep `VentureObjectives` as a vector through selection.
- **Never edit** `idea_gen/evaluator.py`, the 10 gates, `data/killed.json`, or verification pass/fail semantics to force a pass. Never loosen a gate for a survivor.
- **Never use an LLM judge as the sole verifier.** External registry / sourced economics / prepay only.
- **Never present** a stub `not_run` / `not_configured` hook result as verified or passed.

## Layout (Phase 1)

- Runtime package: `idea_gen/` (flat layout; `src/ideation/` rename is Phase 2).
- **stdlib-only execution**: `python3 -m idea_gen run` and `python3 tests/test_pipeline.py` require no `pip install`.
- **uv optional**: `pyproject.toml` defines optional dev tools (`ruff`, `pyright`, `pytest`, `fastmcp`) for editors and MCP — not required to run the pipeline.

## Workflows

```bash
python3 tests/test_pipeline.py
python3 tests/test_phase1.py
python3 -m idea_gen run --sessions 2 --domain any --out /tmp/smoke/
python3 -m idea_gen.self_improve --dry-run
```

When uv is installed and dev extras are synced:

```bash
uv run ruff check idea_gen tests
uv run pyright idea_gen
uv run pytest tests/
```

## Grok terminal CLI note

The terminal UI walks `AGENTS.md` recursively and does **not** read `.cursor/rules/*.mdc`. Keep universal rules here; put path-scoped guidance in `.cursor/rules/`.

## Stand-ins (Phase 1)

- Vector store: `idea_gen/vector_store.py` — sqlite3 + FTS5 (`vector_store.backend: sqlite_standin`).
- Centroids: `idea_gen/centroids.py` — k-means on killed-list + stub TF-IDF (`data/centroids.json`, `"stand_in": true`).
- Grounding: `idea_gen/grounding.py` — returns `not_configured` / `not_run` without keys.