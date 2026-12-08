# Cloud-first campaign — first run (50 ideas max)

Date: 2026-12-08
Status: PLAN ONLY — $0 spent, no API called, no key available.
Phase 3 GPU rental: DEFERRED by Akil. Do not rent RunPod / any GPU.

## 0. What is verified already

- Repo: https://github.com/wijeratne-a/idea-gen, main head
  `5990f550f24a36e9726c0f79011a03f26db04c47` (Phase 1 + Phase 2 merged)
- Fresh clone to /tmp/idea-gen-fresh, tests run there, all pass:
  - `tests/test_pipeline.py` 7/7 PASS
  - `tests/test_phase1.py` 9/9 PASS
  - `tests/test_phase2.py` 6/6 PASS
- Local copy `~/workspace/idea-gen-pipeline/` is OUTDATED (pre-Phase 2,
  no `router.py`, no `operators.py` / `mome.py` / `portfolio.py` /
  `tournament.py` / `bandits.py` / `conformal.py`).
  A file-copy sync from the fresh clone was BLOCKED by an execution-risk
  check on that clone, so do NOT rsync/copy it in blindly. Sync by
  re-cloning to a clean directory, or by a Cursor agent pulling main,
  and re-run the three test files before any cloud run.
- No cloud API key in env: `ANTHROPIC_API_KEY` present: False,
  `OPENAI_API_KEY` present: False. No saved credentials found.
  The Dec 7 pasted GitHub PAT is NOT a cloud API key and must never be used.

## 1. Provider / model (cheapest verified tier first)

- Provider: Anthropic
- Model: Claude Haiku 5.5 — $0.10 / $0.50 per 1M tokens in/out,
  official Anthropic pricing, for prompts ≤100K tokens.
  Verified in MASTER_PLAN.md §7.
- IMPORTANT — code default is NOT Haiku: `idea_gen/generators.py`
  defaults `ANTHROPIC_MODEL` to `claude-sonnet-4-5`. To run Haiku,
  set `ANTHROPIC_MODEL=claude-haiku-5-5` in env and confirm the model
  ID is accepted before spending. If the API returns a 404 / unknown
  model, STOP — do not guess another model ID and do not fall back
  to Sonnet (Sonnet 5.5 is $2 / $10 per 1M, 20x the input price).
- OpenAI alternative, only if that is the key Akil provides:
  code default is `gpt-5` in `generators.py`. Its price was NOT
  verified in the plan — check vendor pricing and re-estimate
  before spending a cent on it. Prefer Anthropic Haiku first.

## 2. Campaign shape — 50 ideas max, not 500

- Command (after sync + key + $5 approval, all three required):
  ```bash
  export ANTHROPIC_API_KEY=...   # via secure flow only, never in chat
  export ANTHROPIC_MODEL=claude-haiku-5-5
  python3 -m idea_gen run --sessions 10 --domain any \
    --backend anthropic --out runs/cloud-first-20261208/
  ```
- Why 10 sessions = 50 ideas: `run_sessions()` in `generators.py`
  makes exactly 1 LLM call per session, and each call asks for
  `vs_responses: 5` candidates (config.yaml `sampler.vs_responses: 5`,
  `vs_novelty_p: 0.10`). 10 × 5 = 50 max, fewer if parsing drops lines.
- Operators in code order for the 10 sessions (templates cycle in
  `generators.py`): vs, vs_cot, rd, sit, autotriz, analogical, memo,
  coi, multi_persona, provocateur.
  That includes the requested VS, RD, SIT, AutoTRIZ, plus the other
  six templates — the CLI does not have a flag to run only four.
  Do not claim a 4-operator-only run unless that flag is added and tested.
- Strict parsing: only lines matching
  `NAME | PAYER | DECISION | PRICE | BUYERS | MECHANISM | PAYER_DECISION`
  become candidates (`idea_gen/llm_parse.py`). Everything else is
  dropped and logged. No fabricated candidates.
- Dedup + killed-list block (140 entries) + 10-gate evaluator run
  locally on every candidate, as in the stub runs.

## 3. Tournament + DPP + qVS — on survivors only

- `run_sessions()` already runs a paired tournament on gate-passing
  survivors (`idea_gen/tournament.py: run_paired_tournament`).
  HONEST LIMIT: that tournament's default judge is a LOCAL stub
  judge (gate score / hash), not an LLM judge. It ranks survivors;
  it never rescues a gate kill.
- DPP / qVS is NOT in the CLI run. After the run, do it as a
  follow-up step on the survivors only, using `idea_gen/portfolio.py`:
  `dpp_shortlist(qualities, embeddings, k=10, theta=0.7)`,
  `quality_weighted_vendi(...)`, with `embedding_from_text(..., dim=16)`
  (deterministic hash embedding, stdlib fallback). Compare qVS of
  the DPP shortlist vs top-k by quality and record both numbers.
- No LLM tournament judge is to be added in this first run — that
  would add token cost and a new judge-bias surface. If an LLM
  judge is used later, it must use paired rendering (terse +
  elaborated, position-swapped) per MASTER_PLAN §3.

## 4. Token + cost estimate — BEFORE spending

Conservative per LLM call (prompt + 5 pipe-format candidates):
- input: 2,000 tokens (template + domain/angle + instructions)
- output: 1,500 tokens (5 candidates × ~300 tokens, incl. formatting)

10 calls:
- input: 20,000 tokens × $0.10 / 1M = $0.0020
- output: 15,000 tokens × $0.50 / 1M = $0.0075
- generation subtotal: **$0.0095**

Tournament / DPP / qVS: local, $0 (stub judge, stdlib fallback).
If an LLM judge were added later (not in this run):
~20 matches × 2 renders × ~600 in + ~200 out ≈ $0.005 extra.

**Total for this run: ~$0.01, hard cap $5.**
Even at 5× token overrun the run is <$0.10 — 50× under the cap.
The $5 cap is a stop-loss, not a budget to spend. Stop the run if
any call errors, if the model ID is wrong, or if spend approaches $1.

## 5. Verification — what this run does NOT prove

- `idea_gen/verification.py` returns `not_run` until wired.
  Grounding tools in Phase 1 return `not_configured` without keys.
  So a survivor from this run is GATE-PASSING, not VERIFIED:
  no patent / prior-art registry check, no sourced unit economics,
  no prepay test. Label every survivor `unverified` until grounding
  runs (USPTO ODP / OpenAlex / Semantic Scholar, free tiers, keys
  via env, never committed).
- Up-to-par (MASTER_PLAN §1) still requires, separately:
  genuinely novel AND economic value — no direct competitor for the
  same outcome/buyer, no prior art checked against a real registry,
  price × buyers × repeat ≥ $3M/yr honestly counted, 2/5 prepay.

## 6. Acceptance

Pass if EITHER:
- ≥1 survivor passes all 10 gates AND the novelty + economic-value
  checks in §5 (labelled unverified until grounding), with its
  kill test written out; OR
- 0 survivors, with a diagnosed kill reason from the fixed taxonomy
  in `idea_gen/self_improve.py` — e.g. `missing_data` (LLM left
  incumbent / payer / price blank, so gates killed by design),
  `mode_collapse`, `low_divergence`, `evaluator_too_strict`,
  `fake_verification`. A 0-survivor run is a FAILED run to diagnose,
  not an unlucky one. Do not loosen a gate to force a survivor.

## 7. What is missing — needs Akil next

1. **A key**: `ANTHROPIC_API_KEY`, from console.anthropic.com
   (Anthropic account with API billing enabled). Get it there,
   enter it ONLY via Muse's secure credential flow, never paste
   it in chat. It is a pay-as-you-go key; this run should cost ~$0.01.
   Alternative: an OpenAI key (`OPENAI_API_KEY`, platform.openai.com)
   — but then re-estimate cost first, do not assume Haiku pricing.
2. **$5 approval in chat**: approve the $5 hard cap for this 50-idea
   run, with the model locked to Haiku 5.5 as in §1.
3. Do NOT run until both (1) and (2) are done. Do NOT spend, do NOT
   call a paid API, until then.

## 8. Push note

This plan file is local only for now. It goes to `idea-gen` only
via a Cursor agent (no Muse MCP push/merge — Akil's approval
bypass is Cursor-side merges only). No secrets are in this file.