# MASTER PLAN — idea-gen

Phase 2 status (Dec 8 2026): Cloud divergence modules landed in flat `idea_gen/`
(router, operators, mome, portfolio, tournament, bandits, conformal); acceptance
via `tests/test_phase2.py` + existing Phase 0/1 smoke tests. Not merged until reviewed.

Status: governing plan, approved by Akil Dec 7 2026 (pasted full plan 23:56 PST).
Repo: https://github.com/wijeratne-a/idea-gen (public, branch `main`).
Local copy: `~/workspace/idea-gen-pipeline/` (this directory is the local
working copy; the repo is the source of truth once pushed).
Development was PAUSED until this plan existed. No code is to be written
outside the phases below, and no phase PR is merged unless its tests pass
and its diff has been reviewed.

No FishAI work, no aquatic-globe work, no Teledyne data / time / templates.
This generator is an INTERNAL tool for Akil. It is not a product to sell;
if it ever became one, that is a separate decision under the "no thin AI
wrapper" rule (AI backstage, finished outcome sold).

## 1. Objective — what "up to par" means

Up to par = **a genuinely novel idea that has economic value**.
Both, separately, never averaged. A valuable copycat fails. A novel toy
fails. Paper scores are not value.

### 1.1 Genuinely novel
- No direct competitor selling the same outcome to the same buyer.
- No prior art / patent covering it — checked against a real registry,
  not LLM-claimed. Status must be `verified`, `contradicted`, or
  `unverified`; never a fabricated clearance.
- Far in embedding space from every killed-list entry and existing
  product (dedup cosine threshold 0.95 in `config.yaml`; novelty distance
  = 1 − max prior-art / archive cosine similarity).
- Wins a novelty Elo / tournament against known ideas, not just looks
  different. Compression progress: a breakthrough looks unfamiliar at
  first yet compresses cleanly once articulated; pure noise and familiar
  ideas both score ~0.

### 1.2 Economic value
- A named payer who already spends on that decision, or loses real money
  if they get it wrong. Payer ≠ sufferer unless the sufferer holds budget.
- Price × buyers × repeat clears **$3,000,000/yr**, honestly counted
  (`gates.tam_floor_usd`, a kill gate). $50M+ is NOT a kill gate
  (dropped 2026-11-11); record the plausible path to $50M as a ranking
  signal only.
- Kill test: 5 payers share 90 days of records, 2/5 prepay. Both high on
  paper but no prepay = kill it.
- Start-capital discipline from LOOP_BRIEF: test under $5,000, first
  revenue $25,000. Hardware / capital / permits / team are NOT kills.

### 1.3 The 10 payer-first gates (hard fail kills, unchanged)
From `~/AGENTS.md`, implemented in `idea_gen/evaluator.py`:
1 payer+decision, 2 incumbent + free alternative, 3 data access <90 days,
4 edge, 5 SaaS vs consulting (repeatable), 6 buildable v1 in weeks,
7 backtestable validation, 8 works (real payer pays repeatedly),
9 one-flip aha, 10 distribution to first 10 without a 6+ month
enterprise cycle. Kill-plus-improve: every kill logs a 1-sentence kill
reason AND an improved version fixing that exact reason.
These gates are a FLOOR, not the goal. The goal is §1.1 + §1.2.

## 2. Architecture — 4-stage closed loop

The four coupled pathologies this architecture neutralizes:
- Post-training typicality collapse: RLHF/DPO reward includes a
  familiarity bias (α ≈ 0.6), sharpening the policy onto high-likelihood
  modes; per-input semantic diversity falls 67–80%.
- Creativity / hallucination entanglement: the same circuits do
  imaginative recombination and factual fabrication. No prompt or
  temperature knob can maximise both. Generation and verification must
  be architecturally isolated.
- Unidentifiable judge biases: naive Bradley–Terry converges to
  apparent quality = true quality + bias × presentation covariates;
  adding comparisons never fixes verbosity / position bias without
  within-item variation.
- Ideation–execution gap: in a 43-project RCT (>100 hrs each), AI ideas
  rated highly novel on paper dropped −1.98 overall points on execution;
  predicted vs realised excitement Spearman ρ = −0.386. LLM judges alone
  are not verification.

### Stage 1 — Dual-Track Divergence Engine
Generate wide, from the tail, with structural operators — never 1 "best"
idea, never temperature alone.

Track A — local / self-hosted open-weight (exact logit + activation
control). Only here are sampling controls applied. Sampler order:
DRY → EES → XTC, then temperature.
- DRY (Don't Repeat Yourself): sequence penalty on repeated suffixes.
- EES (Entropy Equilibrium Sampling): hyperparameter-free truncation at
  first k with normalised top-k entropy < cumulative mass.
- XTC (Exclude Top Choices): stochastically drop dominant head tokens,
  keep the plausible underdog; τ ∈ [0.1, 0.2], ρ ∈ [0.3, 0.5].
- Temperature is a risk knob, not a creativity knob: T 1.0–1.3.
- Opportunity Recognition steering (NNsight v0.8, CUDA-graph-safe):
  h ← h + α·r, α = 3.5, operating band [2.5, 5.5], validated to
  neutral-text KL ≤ 0.09 (breaks down at α = 7.0). FP8 / INT8 / BF16
  weights only — INT4 degrades steering.
- Serve on vLLM V1 / SGLang / llama-server. Never pass temperature /
  top_p / top_k to cloud reasoning models (see §7).

Track B — commercial frontier APIs (distribution recovery + cognitive
operators, sampling knobs locked — see §7).
- Verbalized Sampling: request 5 candidates with calibrated tail
  probability p < 0.10, not 1 best idea. VS-CoT / VS-Multi variants.
- Recoding-Decoding: random priming phrase + random diverting token at
  each new idea boundary (positional attention bias).
- AutoTRIZ: 4-module contradiction pipeline, 39 parameters × 40
  principles, deterministic matrix lookup — never let the LLM invent
  principles.
- SIT: 5 Closed-World templates (Subtraction, Multiplication, Division,
  Task Unification, Attribute Dependency) via Coach / Generator /
  Provocateur personas.
- Analogical Prompting + MeMo mental models: 3–5 structurally analogous,
  domain-distant exemplars, first-principles / inversion / abstraction.
- Graph of Thoughts + MCTS (PUCT), Chain-of-Ideas (forward/backward
  citation chains), LLM Discussion wrapper for technical + commercial
  personas inside GoT aggregation nodes.

Routing: non-stationary multi-armed bandit over (model_track, operator)
arms. Reward = normalised ΔMOQD hypervolume + verification-cascade
credit. Arms saturate, so use Discounted-UCB (γ 0.90–0.98), Sliding-Window
UCB for abrupt shifts, EXP3.S for adversarial drift, LinUCB for
contextual routing (archive fill rate, vertical, island stagnation,
prior-art density). Start with D-UCB γ = 0.95.

### Stage 2 — Multi-Stage Verification Cascade
Ground EVERY claim against live registries BEFORE deep critique compute.
Rate-limited FastMCP servers (see §6). Order: cheap / fast checks first
(dedup, killed-list, prior-art keyword), then expensive grounding, then
tournament, then red-team execution audit on the top 15–25 only.
- Patent / prior-art: USPTO ODP, Google Patents BigQuery, EPO OPS,
  Lens.org / PatSnap. Never claim clearance from an LLM.
- Literature: OpenAlex, Semantic Scholar (batch 500 IDs/call), arXiv,
  Europe PMC, Crossref.
- Financials: SEC EDGAR (incumbent margins, R&D, 10-K risk factors),
  FRED (macro rates).
- Market / developer signals: HN Algolia, GitHub, Product Hunt, Exa /
  Tavily neural web grounding.
- All verification hooks return `not_run` until wired
  (`idea_gen/verification.py`). A survivor is never presented as verified
  on the strength of a stub. Unit economics must be sourced, not
  candidate self-report arithmetic.

### Stage 3 — CVT-MOME Archive
Never collapse novelty + feasibility into a scalar before selection.
- Encode each venture genome into a dense embedding + explicit structural
  descriptors (capital intensity, B2B/B2C, regulatory complexity).
  Project via cosine UMAP (n_neighbors=30, min_dist=0.1) into 6–10d.
- k-means over 10,000 reference embeddings (patents, startups, papers)
  gives N = 100–500 Centroidal Voronoi Tessellation centroids. A
  candidate maps to its nearest niche.
- Inside each cell, maintain a local non-dominated Pareto front over
  f = (novelty, feasibility, economic viability, moat). Retain a
  candidate only if no occupant dominates it; evict dominated occupants.
- Score: MOQD-Score = sum over occupied cells of dominated hypervolume
  vs a nadir reference point. Use CMA-MAE annealed thresholds (α ∈ (0,1])
  for continuous emitter adaptation, to avoid greedy lock-in.
- Evolution: FunSearch-style islands, periodic resets of lowest-scoring
  islands, best elite never migrates (speciation). ShinkaEvolve parent
  sampler: performance-and-novelty weighted, with a two-stage novelty
  rejection gate — any draft with max cosine similarity to island
  history > 0.95 goes to an LLM semantic-novelty check before grounding
  or tournament compute is spent.
- Current code (`idea_gen/archive.py`) is single-elite MAP-Elites on a
  Cartesian Mechanism × Payer-Decision grid, QD-Score = sum of elite
  fitnesses. Phase 2 upgrades it to CVT-MOME Pareto fronts; the Cartesian
  grid stays as a fallback / smoke-test path until then.

### Stage 4 — Portfolio + Risk Gate
- Extract 10–25 ventures with Fast Greedy Cholesky MAP Inference for
  Determinantal Point Processes: log P(Y) ∝ θ·Σrᵢ + (1−θ)·log det(S_Y),
  θ ≈ 0.7, O(N²M) time. Quality + diversity jointly, not top-k quality.
- Audit with Quality-Weighted Vendi Score (qVS): qVS = mean quality ×
  Vendi Score (effective number of distinct concepts, q=1 default).
  Compute eigenvalues via the dual covariance when n > d.
- Conformal Risk Control (CRC): wrap the feasibility predictor s(x) in
  a promotion threshold λ̂ chosen so expected execution-failure risk
  ≤ α ∈ [0.10, 0.20], finite-sample, no parametric assumptions.
  Until n ≥ 30 internal execution records exist, bootstrap calibration
  with HindSight time-split backtesting: constrain grounding to a 2022
  cutoff, measure hit rate against 2023–2026 funded startups / granted
  patents / high-impact papers, plus automated MVP / unit-economics
  smoke tests. Append every real customer-discovery and prototype
  outcome to the calibration table so the engine tightens each cycle.

## 3. Tournament — bias-aware ranking (never pointwise 1–10)
Pointwise LLM rubric grading suffers scale compression and poor expert
correlation. Use pairwise / multi-way tournaments only:
- Paired Rendering (identifiability): every surviving venture rendered
  BOTH terse (~120 words) and elaborated (~450 words), plus
  position-swapped pairs, plus cross-family judges. This is what makes
  verbosity / position bias identifiable (profile-likelihood curvature
  0.0000 → 10.8–172.7 nats across pool sizes 8–40).
- Bias-Aware Bradley–Terry: Pr(win) = σ(θ_a − θ_b + Σ c_m·(x_a − x_b) + κ),
  θ = latent quality, κ = first-position bias, c = presentation
  covariates (verbosity, formatting, self-preference).
- OpenSkill (Weng–Lin Plackett–Luce, MIT, patent-free): online streaming
  updates; conservative rank = μ − 3σ.
- Global recalibration after each wave: Gamma-prior EM / Hunter MM.
- Matchmaking by Expected Information Gain (D-optimality):
  U(g) = det(I + Σ·F_g); pick argmax with p=0.75, coverage-weighted
  random with p=0.25; cap appearances per entrant; at most one repeat
  per pair. Cost strategy: bulk matches on cheap debiased judges,
  anchored by sparse frontier matches (frontier models show no
  detectable verbosity bias; debiasing lifts biased-but-competent cheap
  judges' top-k recall by +0.20 to +0.32).

## 4. SELF-IMPROVEMENT LOOP — first-class, not an appendix

This loop runs ON the pipeline itself, every campaign. Its objective is
§1: a genuinely novel idea with economic value. It does not optimise
gate-pass rate, QD-Score alone, or LLM-judge scores.

### 4.1 Score (frozen)
After each run, freeze: MOQD hypervolume, coverage, survivor rate,
survivors passing §1.1 AND §1.2 separately, kill reasons by gate,
novelty distance distribution, qVS of the shortlist. This frozen score
is the A/B baseline. A run with 0 survivors is a FAILED run, not an
unlucky one — diagnose it (see §4.2, and the Dec 8 stub run: 30
generated, 1 deduped, 29 gate-killed, 0 survivors, QD 0 — diagnosis was
missing data, not bad ideas: the stub leaves incumbent / payer / price
blank, so gates kill by design).

### 4.2 Diagnose (fixed taxonomy only — no free-form guessing)
1. mode collapse — same mechanism, different domain; pairwise
   embedding similarity up, clusters down.
2. low divergence — too few distinct clusters / cells occupied.
3. evaluator too strict / loose — gates killing on blank fields, not
   real evidence; or passing on unverified claims.
4. missing data — incumbent / payer / price / data source blank, so a
   gate kills by design. This is an input failure, not a generation
   failure.
5. fake verification — LLM judge passed it, no external check; or a
   hook returned a pass without a registry lookup.

### 4.3 One edit, one variable at a time
Pick ONE edit for that exact failure, and only that one. Gates, the
evaluator, the killed list, and verification are IMMUTABLE to the loop
(see §4.5). Examples:
- Novel but no value → change the PAYER DECISION, not the mechanism.
  Who loses money, on what date, if this stays broken?
- Valuable but not novel → change the MECHANISM, not the domain:
  tail sampling p<0.10, Recoding-Decoding, distant analogy, SIT
  Subtraction / Task Unification.
- Both low → change the DATA SOURCE: start from a named partner
  willing to hand over 90 days of logs before generating again.
  Do not generate more shapes from the same empty input.
- Both high on paper but no prepay → kill it. Paper novelty + paper
  value is not value until someone pays.
- Evaluator too strict on blank fields → fix the INPUT (wire grounding
  / research fields first), never loosen the gate.
- Stagnation: compression progress decays exponentially with
  stagnation length t − m̂ since the last hypervolume expansion.
  When archive hypervolume does not expand over consecutive rounds,
  trigger FunSearch-style island reset and/or bandit reallocation
  immediately — do not keep generating from a saturated island.

### 4.4 Apply, rerun, keep or revert
Apply the edit versioned (commit + run log), rerun, A/B against the
frozen score. Keep if MOQD / survivor rate / §1 pass rate improves,
revert if it does not. Log every iteration: failure → edit → result,
in the run log and in STATE.md. The log is the learning; without it
the loop is just guessing twice.

### 4.5 Stop rules (hard)
Stop when ANY of these holds, then stop and ask a human — never spin
forever, never silently lower the bar:
- a survivor passes §1.1 AND §1.2 (novel + valuable, verified);
- 5 iterations with no improvement in the frozen score;
- 3 straight kills on the same reason (same gate / same taxonomy);
- a proposed edit would touch a forbidden target (§4.6).
After stopping on failure, the next hunt starts from a named data
partner, not from more prompts.

### 4.6 NEVER (loop invariants)
- Never edit the evaluator, the 10 gates, the killed list, or
  verification to make a run pass. Never loosen a gate to force a
  survivor.
- Never use an LLM judge as the sole verifier. External check only:
  patent RAG, sourced unit economics, prepay.
- Never run unbounded. Max iterations + human checkpoint before any
  survivor is presented as real.
- Never present a stub `not_run` as a pass, and never merge a phase
  whose tests do not pass.

## 5. Schemas (target)
IdeaGenome (Pydantic v2): idea_id, island_id, parent_ids, operator_arm
(e.g. `local_qwen3_xtc_or_steer:autotriz`, `sonnet55_vs_cot:sit_subtraction`),
title, terse_render (≤900 chars, ~120 words), elaborated_render
(≤3500 chars, ~450 words), core_mechanism, contradiction_or_inversion,
target_icp_and_buyer, unit_economics_model, claims[] (GroundedClaim),
behavior_embedding, cvt_cell_id, objectives (VentureObjectives),
openskill_mu (25.0), openskill_sigma (8.333), conformal_exec_score.
GroundedClaim: claim_text, claim_type (prior_art_gap / scientific_
mechanism / market_size / regulatory / unit_economics), source_system
(uspto_odp / bigquery_patents / openalex / semantic_scholar / sec_edgar /
fred / exa / hn_github), source_id, retrieved_at, verification_status
(verified / contradicted / unverified).
VentureObjectives: novelty_distance, bayesian_surprise,
technical_feasibility, economic_viability, defensibility_moat — all
0..1, kept as a VECTOR, never scalarised before DPP.

Mapping to current code: `idea_gen/models.py: Candidate` is the v0
genome (name, payer, decision, price, buyers, mechanism, payer_decision,
incumbent, free_alternative, data_source, aha, tam, kill_test, elo).
Phase 1 adds terse/elaborated renders, claims[], objectives vector, and
openskill fields to Candidate (or a new IdeaGenome alongside it) — it
does NOT delete existing fields, and `data/killed.json` (140 entries)
is never deleted or shrunk.

## 6. Grounding APIs (rate limits are part of the design)
| Layer | Source | Auth / limits | Cost (late 2026) |
|---|---|---|---|
| US patents | USPTO ODP | free key; 4–15 req/s, max 1 in-flight per key | free |
| Global patents + embeddings | Google Patents BigQuery | GCP service account; 1 TB/mo free, $6.25/TB after | free tier |
| EP/PCT | EPO OPS | free registration; 4 GB/wk free | free |
| Patents + papers | Lens.org / PatSnap | API key; PatSnap native MCP | Lens free non-commercial / $1,000/yr commercial |
| Literature | OpenAlex | API key mandatory since Feb 13 2026 (see §7) | free |
| Citation graph | Semantic Scholar | free key; 1 req/s; batch 500 IDs/call | free |
| Preprints / biomed | arXiv, Europe PMC, Crossref | arXiv 1 req/3s; others keyless | free |
| Financials | SEC EDGAR | no key; mandatory User-Agent, 10 req/s aggregate | free |
| Macro | FRED | free key, 120 req/min | free |
| Web grounding | Exa 3.0 / Tavily | Exa 10 QPS free / 25 PAYG; Tavily 100 RPM free | Exa $10/mo free tier; Tavily 1K free credits/mo |
Engineering caveats: PatentsView paused Mar 20 2026; PEDS retired Mar
2025; Google Patents full text is US-only, dates are YYYYMMDD ints,
never SELECT * on the 2.74 TB table; never place uncached Semantic
Scholar calls on the latency-critical path; cache OpenAlex aggressively.

## 7. Verified vs unverified (checked Dec 8 2026, web search)
| Claim | Verdict | Note |
|---|---|---|
| Cursor rebranded "Grok Build" Nov 30 2026, SpaceX Super Intelligence | VERIFIED | Official announcement Nov 30 2026. |
| Grok terminal CLI ignores .cursor/rules/*.mdc, walks AGENTS.md recursively | VERIFIED | Cursor docs: Terminal UI does not read .mdc; walks repo root down reading AGENTS.md / CLAUDE.md / .grok/rules/*.md. Dual layout (AGENTS.md + .cursor/rules/*.mdc) is therefore mandatory. |
| Claude Opus 4.7+/5.x, Sonnet 5.x, Fable 5.x, API 2026-10-21: non-default temperature/top_p/top_k → HTTP 400 | VERIFIED | Stronger than stated: under 2026-10-21 even default values 400 on every model; on 4.7+ models non-default 400s regardless of version. |
| OpenAI o-series / GPT-5/6 reasoning reject non-default temperature/top_p/logit_bias/logprobs | PARTIALLY VERIFIED | Temperature/top_p/logprobs confirmed (gpt-5/5-mini/5-nano reject at any effort; GPT-5.1/5.2/5.4 and GPT-6 Sol/Luna only with effort `none`; GPT-6 Astra never). logit_bias rejection NOT confirmed — no source found, not contradicted. Do not hard-code it. |
| Gemini 3.5+/3.6+ Flash deprecated temperature/top_p/top_k | VERIFIED | Google Cloud docs: deprecated, remove from requests; 3.6 ignored now, HTTP 400 in future generations. gemini-3.5-flash itself deprecated Oct 8 2026, auto-routing to 3.6. |
| Token prices: Haiku 5.5 & GPT-6 Luna $0.10/$0.50, Sonnet 5.5 $2/$10, Opus 5.5 $4/$20 (per 1M in/out) | VERIFIED with caveats | Anthropic official pricing confirms Claude prices. Haiku $0.10/$0.50 only ≤100K-token prompts (>$0.50/$2.50 above); Luna $0.10/$0.50 only ≤272K tokens. Luna price via tracker, not vendor page — re-check before a large run. |
| Gemini 3.8 Flash $0.75/$3.75 intro, doubles to $1.50/$7.50 Jan 1 2027 | VERIFIED | Via price tracker Nov 29 2026. Forecast budgets on the durable $1.50/$7.50 rate. |
| USPTO ODP free key, 4–15 req/s, max 1 in-flight; PatentsView paused Mar 20 2026 | VERIFIED | Via secondary sources quoting the official rate-limits page; direct fetch of data.uspto.gov not done. Enforce Semaphore(1) + AsyncLimiter(4,1) regardless. |
| SEC EDGAR 10 req/s aggregate, mandatory User-Agent | VERIFIED | SEC fair-access policy; missing/generic User-Agent → 403. |
| OpenAlex API key mandatory since Feb 13 2026 | VERIFIED | Announcement Jan 13 2026. Nuance: keyless calls still get 100 credits/day for testing, then 409s — "mandatory" holds for production, not literally every request. |
| Campaign cost $6.10 / 500-idea hybrid, $6.72 pure cloud, $50.98 / 1,000-idea ultra-deep | UNVERIFIED | Plan's own arithmetic; not independently reproduced. Do not commit spend on it. Recompute from actual token counts before any paid campaign. Output tokens cost 4–8× input (5× across Anthropic tiers); 80× spread in output-token cost across vendors. |
Do not hard-code a claim you could not verify. Where a build decision
depends on a claim, verify it first and update this table.

## 8. Cursor / Grok Build layout (late 2026)
- Root `AGENTS.md`: universal invariants, uv/ruff/pyright workflows,
  2026 LLM parameter guardrails. The grok terminal CLI reads this, not
  .mdc.
- `.cursor/rules/*.mdc` (<500 lines each, YAML frontmatter alwaysApply /
  globs / description): path-scoped desktop Agent guidance.
- `.cursor/mcp.json`: local FastMCP servers via `uv run python -m ...`
  (stdio), remote Streamable HTTP endpoints, `${env:VAR}` substitution —
  secrets never touch Git. Hosted Cloud Agents do NOT read
  `~/.cursor/mcp.json`; cloud runs must register remote MCP servers at
  cursor.com/agents.
- `permissions.json` allowlist governs unattended read-only tool calls.
- Abandon legacy root `.cursorrules` (deprecated).
- Invariants for agents: NEVER pass temperature/top_p/top_k to the
  locked cloud models; route sampling controls to Track A only. All
  pairwise tournament jobs MUST use Paired Rendering + position swaps.
  Maintain per-cell Pareto fronts; never scalarise before DPP/qVS.
  Enforce `uv run ruff check && uv run pyright && uv run pytest`
  before completing code changes (once uv is adopted in Phase 1;
  until then `python3 tests/test_pipeline.py`).

## 9. Codebase layout (target vs current)
Target (plan): `src/ideation/schemas/`, `inference/router.py`,
`inference/local_hooks.py`, `operators/` (VS, RD, AutoTRIZ 39×40 JSON,
SIT, Analogical, GoT, CoI), `core/mome_archive.py`, `core/portfolio.py`,
`core/tournament.py`, `core/bandits.py`, `core/conformal.py`,
`storage/` (Qdrant hybrid + LadybugDB/HelixDB/ArcadeDB — NOT Kuzu,
archived Oct 10 2025 after Apple's acqui-hire), `mcp_servers/`
(FastMCP grounding + archive), `workflows/graph.py` (LangGraph,
checkpointed, human-in-the-loop Pareto review interrupts), managed
with uv, ruff, pyright, Pydantic Logfire telemetry.
Current (v0, Dec 8): flat `idea_gen/` package, stdlib only, no uv,
no Pydantic, no LangGraph, no vector store. DIVERGENCE DECISION:
do not silently rename everything. Phase 1 keeps `idea_gen/` as the
core package and adds new modules inside it (`mome.py`, `portfolio.py`,
`tournament.py`, `bandits.py`, `conformal.py`, `grounding.py`,
`self_improve.py`, `schemas.py`) with the plan's `src/ideation/`
names recorded as aliases in the module docstrings. A move to
`src/ideation/` is a Phase 2 decision, only if the package outgrows
the flat layout, and only as a single reviewed rename PR.
Embeddings: Voyage 4 ($0.06/1M, 32K context, 200M free starter) for
API quality-per-dollar, or self-hosted Qwen3-Embedding-0.6B/8B or
BAAI BGE-M3 for zero-API-fee volume. Phase 1 uses TF-IDF only (already
in `dedup.py`); a real embedder is a Phase 2 plug-in, not a Phase 1
dependency. Optional advanced track (DivPO, CrPO, model merging,
PatAlign) is OUT of scope until Phase 4, and only on dedicated GPU.

## 10. Roadmap
### Phase 1 — Foundation, MCP Grounding Bus, Archive Skeleton (Days 1–3)
- `uv init` layout (or document why stdlib-only is kept for v0), root
  `AGENTS.md`, scoped `.cursor/rules/*.mdc`, `.cursor/mcp.json`.
- IdeaGenome / GroundedClaim / VentureObjectives schemas (§5).
- Local Qdrant (hybrid dense+BM25) + LadybugDB or HelixDB — or, for
  the $0 tonight build, sqlite-vec + FTS5 as the local stand-in, with
  the Qdrant swap documented as a config change.
- Rate-limited FastMCP tools: USPTO ODP (Semaphore(1)), SEC EDGAR
  (0.12 s pacing + User-Agent), OpenAlex, Semantic Scholar batch,
  Exa 3.0. All return `not_run` / `not_configured` until a key is set;
  no key is ever committed.
- Pre-compute 100–300 CVT centroids over historical patent / startup
  embeddings via pyribs `k_means_centroids()` (or, $0 stand-in, over
  the killed-list + stub embeddings, clearly labelled as such).
- Acceptance: `python3 tests/test_pipeline.py` passes; new schema
  tests pass; grounding tools return `not_run` without keys and do not
  crash; MASTER_PLAN.md is in the repo.
### Phase 2 — Cloud Divergence, CVT-MOME, Debiased Tournament MVP (Days 4–7)
- LangGraph + LiteLLM router with the late-2026 parameter-stripping
  capability registry (strip temperature/top_p/top_k for locked models).
- VS, RD, AutoTRIZ (deterministic 39×40 JSON matrix), SIT, CoI chains.
- Per-cell MOME Pareto fronts (pymoo hypervolume), Chen Fast Greedy
  Cholesky DPP, `vendi.score_dual`, OpenSkill updates, Paired-Rendering
  Bias-Aware Bradley–Terry MAP + EIG D-optimality matchmaking.
- First cloud campaign ($6.72 claimed — recompute first, spend $0
  tonight; stub / free tiers only) and verify bias-identifiability
  curvature (>30 nats) and effective distinct ventures (VS₁).
- Acceptance: tournament ranks a known-good idea above a known-bad
  one after paired rendering; DPP shortlist has higher qVS than
  top-k quality; tests pass.
### Phase 3 — Local Steered Inference + Bandits (Days 8–12)
- Single-GPU vLLM V1 or llama-server, FP8/INT8 open-weight model,
  DRY+EES+XTC logits processor, NNsight v0.8 OR steering (α=3.5,
  KL ≤0.09). D-UCB (γ=0.95) + LinUCB routing, stagnation-triggered
  island resets. Spend: GPU rental only after a hard cost check and
  Akil's explicit approval — NOT tonight.
### Phase 4 — HindSight Backtesting + CRC (Days 13–21)
- HindSight time-split backtest (2022 cutoff vs 2023–2026 outcomes),
  executable MVP / unit-economics smoke tests, CRC promotion
  threshold λ̂ at α ∈ [0.10, 0.20], Logfire spans, calibration table
  appended from every real outcome. Acceptance: CRC certifies a cutoff
  on n≥30 (or HindSight bootstrap before then); backtest hit rate
  reported, not hidden.

## 11. Costs (claimed, unverified — see §7)
- 500-idea hybrid campaign, 600 tournament debates, 15 red-team
  execution audits: $6.10 claimed ($0.012 / idea).
- Pure cloud: $6.72 claimed. 1,000-idea ultra-deep frontier: $50.98
  claimed.
- Tonight's spend target: $0. Stub / free tiers / local only. No paid
  APIs, no GPU rentals without a hard cost check and Akil's approval.
- Routing rule: high-volume divergence to steered local models or
  economy tiers; paired-rendering tournaments on cheap debiased judges
  + mid-tier anchors; flagship reasoning only for the top 15–25
  Pareto elites.

## 12. NOT in scope
- FishAI, aquatic-globe, Teledyne data/templates/time.
- Selling this generator as a product; building in the AI space as a
  thin wrapper.
- Re-pitching killed ideas (franchise diligence, dental audit, defense
  supplier forecast, dog training, appliance sound, desal, HAB, crypto
  family law, council DVR, etc. — see `data/killed.json`, 140 entries).
- Pooled truth-feed / benchmark-feed ideas (industry-moving 0-to-1
  only: a new market, transaction, or decision unlocked by a record /
  data nobody collects).
- DivPO / CrPO / model merging / PatAlign until Phase 4, GPU available.
- Any spend without a cost check; any secret in chat / code / commits.

## 13. How to run (v0, until Phase 2 lands)
```bash
cd ~/workspace/idea-gen-pipeline
python3 -m idea_gen run --sessions 5 --domain any --out runs/<date>/
python3 tests/test_pipeline.py
```
Default backend is `stub`: deterministic scaffolds that leave incumbent
/ data / kill-test blank, so the gate checker kills most of them — that
is the funnel working, and a 0-survivor stub run must be diagnosed as
missing data (§4.2 #4), not as bad ideas. Fill fields from research
(or a real LLM backend) to get survivors. Verification stubs return
`not_run` until wired.
