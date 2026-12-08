# Idea-Generation Pipeline

Payer-first, gate-checked, MAP-Elites idea generation. Built 2026-12-07/08.
No FishAI work, no Teledyne data, no `fishai` / `aquatic-globe` repos.

## Rules baked in

- Gates from `~/AGENTS.md` (10 gates, hard fail kills). **$50M+ is NOT a kill
  gate** (dropped 2026-11-11); the $3M/yr floor is from `LOOP_BRIEF.md`.
  Hardware / capital / permits / team are NOT kills (limitations lifted
  2026-11-08).
- Kill-plus-improve (2026-11-12): every kill logs a 1-sentence kill reason
  AND an improved version fixing that exact reason.
- Industry-moving 0-to-1 only (2026-11-13 pivot): a new market, transaction,
  or decision unlocked by a record/data nobody collects — not another
  benchmark feed. Vary the mechanism, not just the domain (2026-12-01).
- Product sold is a finished outcome; AI is backstage only (no thin wrapper).
- Killed list (`data/killed.json`, 140 entries) is loaded from
  `company-idea-loop/STATE.md` + `LOOP_BRIEF.md` + post-loop kills in
  `MEMORY.md` (franchise diligence re-kill, dental audit kill, defense
  supplier forecast, dog training, appliance sound, desal, HAB, crypto
  family law, council DVR, etc.). Near-duplicates are blocked on sight.
- Verification is NEVER faked: patent RAG / unit-economics / prepay hooks
  return `not_run` until wired (`idea_gen/verification.py`).

## Layout

| path | what it does |
|---|---|
| `config.yaml` | gates, killed-list path, MAP-Elites axes, sampler settings |
| `prompts/` | VS, VS-CoT, RD, SIT, AutoTRIZ, Analogical, MeMo, multi-persona, cross-breed, Elo tournament, provocateur templates |
| `idea_gen/config.py` | stdlib-only YAML-subset loader |
| `idea_gen/models.py` | Candidate record + template rendering |
| `idea_gen/dedup.py` | exact / near-duplicate / TF-IDF cosine (0.95) + killed-list block |
| `idea_gen/archive.py` | MAP-Elites grid (Mechanism x Payer Decision), elite per cell, QD-Score; JSON + SQLite |
| `idea_gen/evaluator.py` | 10-gate checker + kill-plus-improve logger |
| `idea_gen/llm_parse.py` | strict `NAME | PAYER | …` line parser for LLM backends |
| `idea_gen/generators.py` | multi-session runner, stub backend, LLM backends, Elo tournament, cross-breed |
| `idea_gen/verification.py` | stubs: patent/prior-art RAG, unit-economics, prepay-test tracker |
| `idea_gen/__main__.py` | CLI |
| `data/killed.json` | 140 killed/parked/survivor entries (do-not-regenerate list) |
| `tests/test_pipeline.py` | smoke tests: dedup, MAP-Elites insertion, gate kills, killed-list block |

## Run

```bash
cd ~/workspace/idea-gen-pipeline
python3 -m idea_gen run --sessions 5 --domain any --out runs/<date>/
# → runs/<date>/survivors.md, killed.md, archive.json, archive.sqlite, summary.json
python3 tests/test_pipeline.py
```

Default backend is `stub`: deterministic combinatorial scaffolds
(mechanism x payer-decision x angle) that run offline. Stub scaffolds leave
incumbent / data / kill-test blank, so the gate checker kills most of them —
that is the funnel working. Fill those fields from research (or use an LLM
backend) to get survivors.

## Tier 1 — commercial APIs only

```bash
export OPENAI_API_KEY=...        # or ANTHROPIC_API_KEY=...
python3 -m idea_gen run --sessions 5 --domain any --backend openai --out runs/<date>/
# --backend anthropic works the same way. Temperature 0.7 (config).
```

LLM output is parsed strictly: only lines in
`NAME | PAYER | DECISION | PRICE | BUYERS | MECHANISM | PAYER_DECISION`
format become candidates; anything else is dropped.

## Tier 2 — open-weight (EES + DRY + XTC, T 1.0–1.3)

Run an OpenAI-compatible server (e.g. llama.cpp server) with an open-weight
model, sampler chain EES + DRY + XTC, temperature 1.0–1.3, then:

```bash
export OPENAI_BASE_URL=http://localhost:8080/v1/chat/completions
export LOCAL_MODEL=<model-id>
python3 -m idea_gen run --sessions 5 --domain any --backend local --out runs/<date>/
```

Sampler settings live server-side (llama.cpp `--samplers` / sampling params);
the pipeline only sets the temperature band via config
(`sampler.temperature_tier2_min/max`). VS uses 5 responses with p<0.10
novelty cutoff; Elo uses K=32, 3 rounds, start 1500.

## GitHub

No GitHub repo exists for this yet (checked 2026-12-08: `wijeratne-a` has no
`idea-gen-pipeline` repo; GitHub token is expired, so it cannot be created
via API). To put it on GitHub, Akil runs once:

```bash
gh repo create wijeratne-a/idea-gen-pipeline --public --source ~/workspace/idea-gen-pipeline --push
# (needs a fresh `gh auth login` first — the stored token expired)
```

Then Cursor agents can target it with:
`cursor_agents.py create --repo-url https://github.com/wijeratne-a/idea-gen-pipeline ...`
