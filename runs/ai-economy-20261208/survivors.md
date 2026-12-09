# AI-economy hunt — gate-passing survivors

Date: 2026-12-09. Run id: `runs/ai-economy-20261208`.
Brain: local Cursor model only. Spend: $0. No API key, no GPU rental.
Domain: economics of AI. Compliance-filing seats were not generated.
Prior Dec 8 run (PR #6, 38 compliance-seat survivors and 12 kills) was not re-pitched.
`data/killed.json` (140 entries), `idea_gen/evaluator.py`, and the gates were not edited.

**Gate-passing survivors: 47 of 50.** Verification: **not_run**. No patent registry, no sourced economics, no prepay test. A gate pass is not up to par. Up to par still requires novelty and economic value separately, after grounding.

Buyer counts are slices. They are not sourced. TAM is price x 12 x buyers.

## How the 50 were made

Ten sessions, five candidates each. Verbalized sampling kept only tail ideas with p_novel < 0.10.
Discarded before scoring (not in the 50): a generic LLM-cost dashboard (p about 0.62; Helicone, Langfuse, and Portkey already sell it), an AI-Act evidence pack (p about 0.55, and it is the banned compliance-seat mechanism), and a chatbot for a non-AI industry (p about 0.80, outside the domain).
Sessions: 1 VS (labs buying data), 2 VS-CoT (GPU capacity), 3 recoding-decoding (grain moisture, reefer log, licensing exam, grain shrink, deadhead freight), 4 SIT's five closed-world templates on inference-route payment, 5 AutoTRIZ, 6 analogical prompting, 7 mental model, 8 chain of public reports, 9 multi-persona with the skeptic last, 10 provocateur against the obvious GPU-utilization dashboard.
AutoTRIZ lookups, deterministic, from `data/triz_matrix.json`: reliability (index 26) vs loss of time (index 24) = principles [14, 18, 19]; measurement accuracy (index 27) vs productivity (index 38) = principles [25, 31]. No principle was invented.

## Top 3 by stated TAM (still unverified)

1. **Monthly route slip** — payer: Heads of AI platform at companies that already pay more than one model provider. Price $600/month x 1,800 = $12,960,000/yr.
2. **Invoice-versus-success clocks** — payer: FP&A leads who accrue the model-provider bill. Price $700/month x 1,500 = $12,600,000/yr.
3. **Provisioned-throughput idle** — payer: FinOps seats that renew model provisioned-throughput commits. Price $400/month x 2,500 = $12,000,000/yr.

## Portfolio note (local, not a gate)

Stub paired tournament was not used to rescue anyone; every gate survivor scores 10/10, so a stub judge cannot separate them. Quality-weighted Vendi on all 47 survivors: 2.63. DPP shortlist (k=10) qVS 2.95 versus first-10-by-TAM qVS 2.27. Embeddings are the stdlib hash embedding (dim 16), so these two numbers are run-local.
DPP shortlist names: Monthly route slip, MLPerf-to-invoice gap, Route desk moved off the squad, Embedding rebuild toll, Provisioned-throughput idle, Token moisture grade, Queue withdrawal odds, Failed-call burn by tool, Permit versus GPU-load water, Unseen-token shrink factor.

## Survivors

### 1. Monthly route slip

- Session 4 / sit. Tail probability p_novel=0.07 (kept only if < 0.10).
- PAYER: Heads of AI platform at companies that already pay more than one model provider (about 1,800)
- DECISION: Which model serves which task class next month, as a one-page slip finance can post
- PRICE: $600/month, monthly.
- BUYERS: 1,800 (a slice, not a whole industry; not sourced).
- TAM: $600 x 12 x 1,800 = $12,960,000/yr.
- MECHANISM: route_slip
- PAYER_DECISION: post_monthly_route
- Incumbent: Live routing proxies that optimize latency inside the request, not a monthly decision finance signs
- Free alternative: A spreadsheet
- Data source (<90 days): Ninety days of gateway logs already on hand
- Aha: Remove the live screen and what remains, the monthly route slip, is the only artifact finance will sign.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.07. SIT subtraction: delete the dashboard component the buyer assumes is the product.

### 2. Invoice-versus-success clocks

- Session 4 / sit. Tail probability p_novel=0.06 (kept only if < 0.10).
- PAYER: FP&A leads who accrue the model-provider bill (about 1,500)
- DECISION: Where the provider's invoice clock and the count of successful tasks diverge, and which gap to close
- PRICE: $700/month, monthly.
- BUYERS: 1,500 (a slice, not a whole industry; not sourced).
- TAM: $700 x 12 x 1,500 = $12,600,000/yr.
- MECHANISM: two_clock_gap
- PAYER_DECISION: close_or_accept_gap
- Incumbent: Accounts payable holds the invoice; a separate tool holds traces; nobody multiplies them into one gap file
- Free alternative: Compare one invoice to one log by hand
- Data source (<90 days): The invoice export and the task log, both already downloaded monthly
- Aha: Copy the cost clock and change it to count only successful tasks; the copy shows money the original clock cannot.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.06. SIT multiplication.

### 3. Provisioned-throughput idle

- Session 7 / memo. Tail probability p_novel=0.09 (kept only if < 0.10).
- PAYER: FinOps seats that renew model provisioned-throughput commits (about 2,500 seats)
- DECISION: Renew the provisioned-throughput commit or drop to on-demand
- PRICE: $400/month, monthly.
- BUYERS: 2,500 (a slice, not a whole industry; not sourced).
- TAM: $400 x 12 x 2,500 = $12,000,000/yr.
- MECHANISM: ptu_idle
- PAYER_DECISION: renew_or_drop_commit
- Incumbent: Cloud cost tools built for virtual machines, which do not price model provisioned throughput
- Free alternative: The invoice PDF
- Data source (<90 days): The billing export the seat already downloads
- Aha: Provisioned throughput decays into idle tokens the commit still bills, and VM cost tools never see that unit.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.09. MeMo money flow: the commit renews on a clock the VM tool does not share.
- Novelty caution (not a gate): Cloud cost tools cover VMs. This is only the model provisioned-throughput unit.

### 4. Own-task commit exam

- Session 3 / rd. Tail probability p_novel=0.08 (kept only if < 0.10).
- PAYER: Enterprise inference buyers signing an annual model commit (slice: 600 procurement seats, not every AI user)
- DECISION: Which provider commit to sign, scored on the buyer's own held-out tasks
- PRICE: $1,500/month, monthly.
- BUYERS: 600 (a slice, not a whole industry; not sourced).
- TAM: $1,500 x 12 x 600 = $10,800,000/yr.
- MECHANISM: commit_exam
- PAYER_DECISION: sign_annual_commit
- Incumbent: Public arenas (LMSYS and similar) and a weekend vendor bake-off
- Free alternative: A spreadsheet of favorite prompts
- Data source (<90 days): Ninety days of the buyer's real prompts, which they already store, scored against public price cards
- Aha: The public leaderboard is the wrong exam; the binding contract should clear on the questions the buyer actually pays to answer.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.08. RD decode: licensing exam before a practice is allowed to bill. Break: there is no state board here, so the exam binds only the contract.
- Novelty caution (not a gate): Eval platforms (Braintrust, LangSmith) host bake-offs. They do not issue the finance-signed grade that releases the commit.

### 5. Stranded-prompt clock

- Session 7 / memo. Tail probability p_novel=0.08 (kept only if < 0.10).
- PAYER: Owners of production prompts when a model SKU is given a shutdown date (about 3,000 applications)
- DECISION: Migrate now or pay emergency prices when the SKU dies
- PRICE: $300/month, monthly.
- BUYERS: 3,000 (a slice, not a whole industry; not sourced).
- TAM: $300 x 12 x 3,000 = $10,800,000/yr.
- MECHANISM: stranded_prompt_clock
- PAYER_DECISION: migrate_or_wait
- Incumbent: The provider's deprecation email
- Free alternative: Read the email
- Data source (<90 days): Public deprecation calendars plus the prompt store the owner already runs
- Aha: Deprecation is a clock; the missing record is which live prompts call the dying SKU, not which names appear in git.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.08. MeMo failure: money flow breaks at the shutdown date; liability sits on the application owner, not the provider.

### 6. Unseen-token shrink factor

- Session 3 / rd. Tail probability p_novel=0.07 (kept only if < 0.10).
- PAYER: Finance leads at companies with LLM invoices above roughly $30k a month (about 2,000)
- DECISION: Which prompt policy to ban because it bills tokens the end user never sees
- PRICE: $450/month, monthly.
- BUYERS: 2,000 (a slice, not a whole industry; not sourced).
- TAM: $450 x 12 x 2,000 = $10,800,000/yr.
- MECHANISM: shrink_factor
- PAYER_DECISION: ban_or_keep_policy
- Incumbent: Request-level cost tools that do not split shown tokens from hidden reasoning and retry tokens
- Free alternative: Eyeball one trace
- Data source (<90 days): Gateway logs the company already exports
- Aha: A large slice of the bill is tokens the end user never sees, and finance has no shrink factor.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.07. RD decode: grain shrink between elevator and mill.
- Novelty caution (not a gate): Observability tools price the request. The shrink factor (hidden versus shown) is the unowned line.

### 7. Embedding rebuild toll

- Session 9 / multi_persona. Tail probability p_novel=0.05 (kept only if < 0.10).
- PAYER: Teams that store vectors and must pay to rebuild them if they switch embedding models (about 2,200)
- DECISION: Switch embedding models or stay, after the rebuild toll is priced
- PRICE: $400/month, monthly.
- BUYERS: 2,200 (a slice, not a whole industry; not sourced).
- TAM: $400 x 12 x 2,200 = $10,560,000/yr.
- MECHANISM: rebuild_toll
- PAYER_DECISION: switch_or_stay_embedder
- Incumbent: The vector database invoice, which charges the rebuild only after you have started it
- Free alternative: Multiply a token price by a document count on a napkin
- Data source (<90 days): Document counts they have plus public embedding prices
- Aha: The cheaper new embedder is expensive once every stored chunk has to be rebuilt, and that toll is not on the new model's price card.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.05. Skeptic: anyone can multiply. Answer: the stored-chunk count is scattered across indexes, and the napkin misses it.

### 8. Realized fill after preemption

- Session 2 / vs_cot. Tail probability p_novel=0.09 (kept only if < 0.10).
- PAYER: Teams spending at least $15k a month renting GPUs across marketplaces (slice: 2,500 teams, not all GPU users)
- DECISION: Which marketplace SKU to buy this week once queue time and preemption are counted, not the ask price
- PRICE: $350/month, monthly.
- BUYERS: 2,500 (a slice, not a whole industry; not sourced).
- TAM: $350 x 12 x 2,500 = $10,500,000/yr.
- MECHANISM: realized_fill_print
- PAYER_DECISION: pick_marketplace_sku
- Incumbent: Each marketplace (Vast, SF Compute, Shadeform) publishes its own ask or its own book only
- Free alternative: Run one manual benchmark on one host
- Data source (<90 days): Public ask pages plus buyer-side probe logs; five teams can export 90 days without a new sensor
- Aha: The hour you pay for is shorter than the hour on the listing once queue time and preemption are counted.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.09. VS-CoT chain: payer already spends on the SKU; the listing site holds the ask; nobody stores realized hours net of preemption.
- Novelty caution (not a gate): Single-market dashboards exist. The cross-market realized print is the unowned record.

### 9. Prefix-cache dollar outcome

- Session 9 / multi_persona. Tail probability p_novel=0.06 (kept only if < 0.10).
- PAYER: Teams whose prompts are long enough that cache pricing changes the bill (about 1,800)
- DECISION: Keep the prefix on this provider's cache rules or move it
- PRICE: $450/month, monthly.
- BUYERS: 1,800 (a slice, not a whole industry; not sourced).
- TAM: $450 x 12 x 1,800 = $9,720,000/yr.
- MECHANISM: prefix_dollar_outcome
- PAYER_DECISION: move_or_keep_prefix
- Incumbent: Each provider's own cache-hit chart
- Free alternative: Read one provider's cache page
- Data source (<90 days): Ninety days of prefix logs replayed against public cache price cards
- Aha: Each vendor shows its own cache hits; none shows the dollar outcome of moving the same prefix onto the other vendor's rules.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.06. Incumbent's customer persona. Skeptic: the provider shows hit rate. Answer: hit rate is not the cross-vendor dollar outcome.

### 10. Waste-priced seat

- Session 4 / sit. Tail probability p_novel=0.04 (kept only if < 0.10).
- PAYER: Platform leads who will only pay if last month's waste was real (about 1,000)
- DECISION: Whether to keep the routing policy, with the fee set from recovered waste
- PRICE: $800/month, monthly.
- BUYERS: 1,000 (a slice, not a whole industry; not sourced).
- TAM: $800 x 12 x 1,000 = $9,600,000/yr.
- MECHANISM: waste_priced_seat
- PAYER_DECISION: keep_or_drop_policy
- Incumbent: Flat-fee observability subscriptions that bill the same when they find nothing
- Free alternative: Do nothing and pay the provider bill as it stands
- Data source (<90 days): The same gateway logs, scored monthly
- Aha: The price depends on waste found, so a screen that finds no waste cannot send a bill.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.04. SIT attribute dependency: price depends on measured waste. Floor price used in the TAM is the minimum monthly fee.

### 11. Task-escrow release

- Session 10 / provocateur. Tail probability p_novel=0.06 (kept only if < 0.10).
- PAYER: Enterprise buyers who pay a model vendor only if their held-out tasks pass (about 500 buyers)
- DECISION: Release the escrowed fee to the vendor or return it
- PRICE: $1,500/month, monthly.
- BUYERS: 500 (a slice, not a whole industry; not sourced).
- TAM: $1,500 x 12 x 500 = $9,000,000/yr.
- MECHANISM: task_escrow
- PAYER_DECISION: release_or_return_fee
- Incumbent: A master service agreement that pays on the invoice date
- Free alternative: Net-30 and argue later
- Data source (<90 days): The buyer's held-out tasks and the scores, which exist before the contract is signed
- Aha: Put the fee in escrow and the vendor is paid when the buyer's tasks pass, not when the invoice is dated.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.06. Lens juxtapose: escrow release, a mechanism from transactions, forced onto a model purchase.

### 12. Token moisture grade

- Session 3 / rd. Tail probability p_novel=0.06 (kept only if < 0.10).
- PAYER: Buyers of bulk token corpora who pay per token (about 250 lab and enterprise data desks)
- DECISION: Pay dry weight (unique information) or the seller's wet token count
- PRICE: $3,000/month, monthly.
- BUYERS: 250 (a slice, not a whole industry; not sourced).
- TAM: $3,000 x 12 x 250 = $9,000,000/yr.
- MECHANISM: moisture_grade
- PAYER_DECISION: pay_dry_weight
- Incumbent: The seller's token counter
- Free alternative: Compress a sample and eyeball the ratio
- Data source (<90 days): Diligence samples the seller already provides; duplicate and boilerplate rates are computable in days
- Aha: Like moisture in grain, a share of billed tokens is water, and the buyer is paying a dry-weight price for wet weight.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.06. RD decode: grain elevator moisture grade. Break avoided: tokens are not a regulated commodity, so the grade is contractual, not a government stamp.

### 13. Checkpoint rights-delta

- Session 1 / vs. Tail probability p_novel=0.07 (kept only if < 0.10).
- PAYER: Pretraining data leads at organizations that publish model cards for runs above roughly 10B parameters (about 180 such leads)
- DECISION: Continue or scrap a training run after publishers reserve text-and-data-mining rights on URLs already inside the frozen mix
- PRICE: $4,000/month, monthly.
- BUYERS: 180 (a slice, not a whole industry; not sourced).
- TAM: $4,000 x 12 x 180 = $8,640,000/yr.
- MECHANISM: rights_delta_ledger
- PAYER_DECISION: scrap_or_continue_run
- Incumbent: Law-firm one-off memo plus a dataset host's static model card; neither diffs rights after the snapshot
- Free alternative: Hand-sample robots.txt and TDM reservation headers
- Data source (<90 days): Public robots.txt, TDM reservation headers, and Common Crawl URL-index diffs, joinable to a mix sample within 90 days
- Aha: A URL's right to be trained on changes after the snapshot is frozen, and nobody stores that delta against the checkpoint's URL list.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.07. VS tail. Kept because rights-after-snapshot is unowned; static dataset cards are the owned adjacent product.

### 14. Curved retry geometry

- Session 5 / autotriz. Tail probability p_novel=0.05 (kept only if < 0.10).
- PAYER: Teams operating production agents whose tool-call bill exceeds about $10k a month (about 1,200)
- DECISION: Which retry shape to install when a tool fails: repeat the same call, or curve to a different tool
- PRICE: $600/month, monthly.
- BUYERS: 1,200 (a slice, not a whole industry; not sourced).
- TAM: $600 x 12 x 1,200 = $8,640,000/yr.
- MECHANISM: retry_geometry
- PAYER_DECISION: install_retry_shape
- Incumbent: Backoff libraries that repeat the same call
- Free alternative: Exponential backoff in the client
- Data source (<90 days): Ninety days of tool-error logs the operator already has
- Aha: Repeating the same call is a straight line; the cheap recovery is a curve onto a different tool, and the geometry is the record.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.05. AutoTRIZ principle 14 (spheroidality / curvature) from matrix cell reliability×loss-of-time = [14, 18, 19].

### 15. Purchased-pack benchmark bleed

- Session 1 / vs. Tail probability p_novel=0.05 (kept only if < 0.10).
- PAYER: Procurement desks that buy third-party pretraining packs from corpus brokers (about 120 desks)
- DECISION: Reject a paid pack because it contains public benchmark text that would inflate the lab's reported scores
- PRICE: $6,000/month, monthly.
- BUYERS: 120 (a slice, not a whole industry; not sourced).
- TAM: $6,000 x 12 x 120 = $8,640,000/yr.
- MECHANISM: benchmark_bleed_check
- PAYER_DECISION: reject_paid_pack
- Incumbent: Vendor self-certification and academic contamination writeups that are not attached to a specific pack under diligence
- Free alternative: Search a sample for a handful of canary strings
- Data source (<90 days): Public benchmark dumps plus the diligence sample the broker already sends
- Aha: The buyer pays for contamination that flatters the lab's scores and then fails on the customer's real tasks.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.05. VS tail. Not a filing seat; the decision is whether to wire the pack.

### 16. Route desk moved off the squad

- Session 4 / sit. Tail probability p_novel=0.08 (kept only if < 0.10).
- PAYER: CIO offices that want model choice off each application squad (about 800 companies)
- DECISION: Adopt a shared monthly route book instead of letting each squad pick a model
- PRICE: $900/month, monthly.
- BUYERS: 800 (a slice, not a whole industry; not sourced).
- TAM: $900 x 12 x 800 = $8,640,000/yr.
- MECHANISM: moved_route_desk
- PAYER_DECISION: adopt_shared_route_book
- Incumbent: Each squad's ad-hoc choice, sometimes written in a wiki
- Free alternative: The wiki page
- Data source (<90 days): Per-squad model identifiers in logs they already have
- Aha: Split the job and move the choice off the squad and onto a monthly clock, and the moved part is what has a price.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.08. SIT division. Repeat is the monthly book, not a workshop.

### 17. Failed-call burn by tool

- Session 7 / memo. Tail probability p_novel=0.06 (kept only if < 0.10).
- PAYER: Operators of agents that pay per tool call (about 2,000 operators)
- DECISION: Disable a tool or raise its retry cap, based on dollars burned by failures
- PRICE: $350/month, monthly.
- BUYERS: 2,000 (a slice, not a whole industry; not sourced).
- TAM: $350 x 12 x 2,000 = $8,400,000/yr.
- MECHANISM: failed_call_burn
- PAYER_DECISION: disable_or_raise_cap
- Incumbent: The framework's log viewer, which counts errors and not the paid retries
- Free alternative: Search the logs
- Data source (<90 days): Tool-call spans the operator already stores for 90 days
- Aha: A failed tool call is not free; each retry is another paid call, and that burn is not a line on the tool's price page.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.06. MeMo failure mode: the tool vendor holds the success log; the operator holds the retry bill; neither joins them.

### 18. Frozen-basket reprice

- Session 5 / autotriz. Tail probability p_novel=0.07 (kept only if < 0.10).
- PAYER: FP&A leads with an annual model commit they can reopen (about 700)
- DECISION: Reopen or keep the commit this month based on one frozen task basket, not a continuous eval
- PRICE: $1,000/month, monthly.
- BUYERS: 700 (a slice, not a whole industry; not sourced).
- TAM: $1,000 x 12 x 700 = $8,400,000/yr.
- MECHANISM: periodic_basket
- PAYER_DECISION: reopen_or_keep_commit
- Incumbent: An annual bake-off that goes stale, plus public leaderboards
- Free alternative: Watch the leaderboard
- Data source (<90 days): One frozen prompt basket plus public price changes, comparable against the last 90 days of invoices
- Aha: Continuous scoring is noise; a periodic reprice of one frozen basket is the action that reopens the contract.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.07. AutoTRIZ principle 19 (periodic action), same cell [14, 18, 19]. Distinct from the pre-sign exam: this reopens a contract already signed.

### 19. Task porosity map

- Session 5 / autotriz. Tail probability p_novel=0.08 (kept only if < 0.10).
- PAYER: Platform leads deciding which task classes may drop to a cheaper model (about 1,100)
- DECISION: Which classes are porous enough to leak downward without a visible failure
- PRICE: $550/month, monthly.
- BUYERS: 1,100 (a slice, not a whole industry; not sourced).
- TAM: $550 x 12 x 1,100 = $7,260,000/yr.
- MECHANISM: porosity_map
- PAYER_DECISION: leak_or_hold_class
- Incumbent: General model routers that guess a route per request
- Free alternative: Hand-label fifty prompts
- Data source (<90 days): The team's labeled failures from logs they already keep
- Aha: Only some task classes are porous; the map of those classes is the asset a per-request router only guesses at.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.08. AutoTRIZ principle 31 (porous materials), cell [25, 31]. Applied as a map of where requests may pass through, not as a thinner dashboard.
- Novelty caution (not a gate): Commercial routers exist. This sells the measured map, not another router.

### 20. Buyer clock receipt

- Session 3 / rd. Tail probability p_novel=0.05 (kept only if < 0.10).
- PAYER: Teams that dispute a month of rented GPU invoices (about 2,000 buyers, not the operators)
- DECISION: Accept or dispute the month's GPU invoice using a clock reading the seller does not write
- PRICE: $300/month, monthly.
- BUYERS: 2,000 (a slice, not a whole industry; not sourced).
- TAM: $300 x 12 x 2,000 = $7,200,000/yr.
- MECHANISM: buyer_clock_receipt
- PAYER_DECISION: dispute_or_accept_invoice
- Incumbent: The provider's utilization dashboard
- Free alternative: Trust the invoice
- Data source (<90 days): Short probe kernels inside jobs the buyer already runs; 90 days of readings backtest against invoices
- Aha: Like a reefer thermometer the shipper does not control, the buyer needs a clock the seller cannot edit.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.05. RD decode: reefer temperature log. Distinct from the operator derate file, which the seller writes before the sale.

### 21. Cross-host wasted epochs

- Session 9 / multi_persona. Tail probability p_novel=0.05 (kept only if < 0.10).
- PAYER: Fine-tune buyers who can run the same small job on two hosts (about 3,000 teams)
- DECISION: Stop on this host or move, once wasted billed epochs are compared across hosts
- PRICE: $200/month, monthly.
- BUYERS: 3,000 (a slice, not a whole industry; not sourced).
- TAM: $200 x 12 x 3,000 = $7,200,000/yr.
- MECHANISM: cross_host_epochs
- PAYER_DECISION: stay_or_move_host
- Incumbent: Each host's own loss curve, which cannot show the other host
- Free alternative: Trust the host you already use
- Data source (<90 days): A paired job the buyer can run on two hosts inside 90 days; the curves are the backtest
- Aha: Each host shows its own loss curve; nobody shows that the other host would have finished in fewer billed epochs.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.05. Small-buyer persona. Skeptic: the host already plots loss. Answer: the host cannot plot the rival host. That is the record.

### 22. Developer-free load letter

- Session 10 / provocateur. Tail probability p_novel=0.04 (kept only if < 0.10).
- PAYER: Grid planning desks at utilities that must accept or delay a large AI load (about 150 desks)
- DECISION: Approve the large-load contract or delay the substation
- PRICE: $4,000/month, monthly.
- BUYERS: 150 (a slice, not a whole industry; not sourced).
- TAM: $4,000 x 12 x 150 = $7,200,000/yr.
- MECHANISM: developer_free_load
- PAYER_DECISION: approve_or_delay_load
- Incumbent: The developer's own megawatt letter and a consultant study paid by the developer
- Free alternative: Trust the letter
- Data source (<90 days): Public queue filings and public trade statistics on accelerators, readable within 90 days
- Aha: The utility is stuck if it trusts a megawatt letter the developer wrote; it needs a record the developer does not write.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.04. Lens invert, second payer: the grid, not the data center, holds the budget for being wrong.

### 23. Licensor corpus grade

- Session 6 / analogical. Tail probability p_novel=0.05 (kept only if < 0.10).
- PAYER: Data owners who license corpora to labs and are discounted for being ungraded (about 400 licensors)
- DECISION: Price the license off a grade (duplicates, language mix, rights clarity) or sell raw at the worst buyer's discount
- PRICE: $1,500/month, monthly.
- BUYERS: 400 (a slice, not a whole industry; not sourced).
- TAM: $1,500 x 12 x 400 = $7,200,000/yr.
- MECHANISM: licensor_grade
- PAYER_DECISION: price_or_discount_license
- Incumbent: One-off counsel and a static dataset card the licensor writes about itself
- Free alternative: Ship no grade and accept the lower price
- Data source (<90 days): A sample the licensor already holds; grading a sample takes days, not a new collection program
- Aha: Ungraded data clears at the worst buyer's discount; the grade is what lets the owner keep the premium.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.05. Analogy: grain grades. Break: an owner may refuse a grade that lowers price. Survives because buyers already demand samples and pay more when the sample is scored by someone other than the seller.

### 24. Serverless cold-second tax

- Session 2 / vs_cot. Tail probability p_novel=0.09 (kept only if < 0.10).
- PAYER: Product teams routing burst inference to serverless GPU hosts (about 1,500 teams)
- DECISION: Keep a warm pool or pay cold starts that the GPU-second price hides
- PRICE: $400/month, monthly.
- BUYERS: 1,500 (a slice, not a whole industry; not sourced).
- TAM: $400 x 12 x 1,500 = $7,200,000/yr.
- MECHANISM: cold_second_tax
- PAYER_DECISION: set_warm_pool
- Incumbent: Each host's own metrics screen, which the buyer cannot compare across hosts
- Free alternative: Read one invoice
- Data source (<90 days): Request logs the team already exports (queue duration versus billed GPU time)
- Aha: The invoice's GPU-seconds hide the seconds the user waited before the GPU was theirs.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.09. VS-CoT.
- Novelty caution (not a gate): Hosts show their own cold-start chart. The missing record is the dollar tax across hosts on one workload.

### 25. Unsent request shadow

- Session 9 / multi_persona. Tail probability p_novel=0.04 (kept only if < 0.10).
- PAYER: Operators deciding whether to buy a higher provider rate tier (about 1,500)
- DECISION: Buy the higher tier or stay, counting requests the client never sent
- PRICE: $400/month, monthly.
- BUYERS: 1,500 (a slice, not a whole industry; not sourced).
- TAM: $400 x 12 x 1,500 = $7,200,000/yr.
- MECHANISM: unsent_shadow
- PAYER_DECISION: raise_tier_or_stay
- Incumbent: The provider's count of rejected requests, which starts only after the request is sent
- Free alternative: Count the provider's rejection codes
- Data source (<90 days): Client-side limiter logs the operator already has
- Aha: The upgrade decision uses the vendor's rejection count, which misses requests your client never fired.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.04. Skeptic: rejection dashboards exist. Answer: they cannot see the request that was never sent. That shadow is the record.

### 26. Batch-window redo rate

- Session 9 / multi_persona. Tail probability p_novel=0.07 (kept only if < 0.10).
- PAYER: Teams choosing batch inference prices versus realtime (about 1,600)
- DECISION: Send the workload to batch, or not, once redo-at-realtime cost is counted
- PRICE: $350/month, monthly.
- BUYERS: 1,600 (a slice, not a whole industry; not sourced).
- TAM: $350 x 12 x 1,600 = $6,720,000/yr.
- MECHANISM: batch_redo_rate
- PAYER_DECISION: send_batch_or_not
- Incumbent: The provider's batch price page and SLA paragraph
- Free alternative: Try batch once
- Data source (<90 days): Their deadline rules plus observed batch completion times from logs they have
- Aha: Batch is cheaper per token until a missed window forces a realtime redo, and that redo rate is not on the price page.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.07. Skeptic: SLAs exist. Answer: the SLA is not your redo rate.

### 27. Reservation confession file

- Session 10 / provocateur. Tail probability p_novel=0.04 (kept only if < 0.10).
- PAYER: CFOs of companies that hold reserved GPUs their operators report as busy (about 800 CFOs or controllers)
- DECISION: Cut the reservation next month
- PRICE: $700/month, monthly.
- BUYERS: 800 (a slice, not a whole industry; not sourced).
- TAM: $700 x 12 x 800 = $6,720,000/yr.
- MECHANISM: reservation_confession
- PAYER_DECISION: cut_or_keep_reservation
- Incumbent: The operator's utilization screen, which is the wrong direction for the person who pays
- Free alternative: Ask the platform team how busy they are
- Data source (<90 days): Reservation invoices plus job-presence logs; five finance teams can pull 90 days
- Aha: The operator wants the pool to look full; the payer needs the hours that were reserved with no job on them.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.04. Lens invert: the buyer does not want higher utilization. The payer is the CFO, the counterparty of the operator.

### 28. Pausable-job power block

- Session 10 / provocateur. Tail probability p_novel=0.05 (kept only if < 0.10).
- PAYER: Energy managers at AI halls who choose firm versus interruptible power (about 180 managers)
- DECISION: Which blocks of load to put on the interruptible rate
- PRICE: $3,000/month, monthly.
- BUYERS: 180 (a slice, not a whole industry; not sourced).
- TAM: $3,000 x 12 x 180 = $6,480,000/yr.
- MECHANISM: pausable_block
- PAYER_DECISION: assign_interruptible_block
- Incumbent: The utility account manager and a tariff PDF
- Free alternative: Read the tariff
- Data source (<90 days): Job checkpoint flags the hall already logs, joined to the tariff's interruptible windows
- Aha: The expensive decision is which jobs can actually pause, not the hall's average efficiency number.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.05. Lens exaggerate: take power cost high enough that the average-efficiency dashboard stops mattering.

### 29. Shipped-card freshness

- Session 1 / vs. Tail probability p_novel=0.04 (kept only if < 0.10).
- PAYER: Counsel and training owners who ship open-weight checkpoints with a data statement (about 150 teams)
- DECISION: Whether the data statement on an already-shipped checkpoint is still true this month
- PRICE: $3,500/month, monthly.
- BUYERS: 150 (a slice, not a whole industry; not sourced).
- TAM: $3,500 x 12 x 150 = $6,300,000/yr.
- MECHANISM: card_freshness
- PAYER_DECISION: republish_or_keep_card
- Incumbent: The model card template itself, which is a document, not a monthly recheck
- Free alternative: Leave the README unchanged
- Data source (<90 days): The card's cited URL list plus a fresh header fetch, runnable in days
- Aha: The card was true on release day; the rights and the URLs keep moving, and the shipped statement does not.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.04. VS tail. Distinct from the mid-run scrap decision: this is the already-shipped statement.

### 30. Curtailment-degree print

- Session 6 / analogical. Tail probability p_novel=0.06 (kept only if < 0.10).
- PAYER: Operators of AI halls on interruptible power, and the offtakers who share the penalty (about 250 sites)
- DECISION: Pre-shed a block of jobs or pay the interruptible penalty when a grid notice hits
- PRICE: $2,000/month, monthly.
- BUYERS: 250 (a slice, not a whole industry; not sourced).
- TAM: $2,000 x 12 x 250 = $6,000,000/yr.
- MECHANISM: curtailment_degree
- PAYER_DECISION: preshed_or_pay_penalty
- Incumbent: The ISO's public notice board, which is not joined to whether jobs were checkpointed
- Free alternative: Watch the ISO website
- Data source (<90 days): Public ISO notices plus five halls' shed logs over 90 days
- Aha: Heating-degree products exist for weather; AI halls have no curtailment-degree print tied to whether the job can pause.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.06. Analogy: weather-derivative degree-day index. Break: basis risk between the ISO zone and the hall. Survives by printing the hall, not the zone.

### 31. MLPerf-to-invoice gap

- Session 8 / coi. Tail probability p_novel=0.04 (kept only if < 0.10).
- PAYER: Hardware buyers at neoclouds and labs choosing a GPU SKU (about 250 buyers)
- DECISION: Buy the SKU that wins the public benchmark or the SKU that wins their invoice
- PRICE: $2,000/month, monthly.
- BUYERS: 250 (a slice, not a whole industry; not sourced).
- TAM: $2,000 x 12 x 250 = $6,000,000/yr.
- MECHANISM: benchmark_invoice_gap
- PAYER_DECISION: pick_sku
- Incumbent: Public MLPerf tables
- Free alternative: Read MLPerf and stop
- Data source (<90 days): Public MLPerf results plus a sample of the buyer's job mix
- Aha: The public benchmark is someone else's workload; the gap from that table to your invoice is the decision.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.04. Chain link: public MLPerf inference results. Insight: a leaderboard is not a bill.

### 32. Own-model recycle ratio

- Session 1 / vs. Tail probability p_novel=0.06 (kept only if < 0.10).
- PAYER: Data-mix owners at labs that already train on synthetic tokens generated by their previous model (about 200)
- DECISION: Cap the share of next-run tokens that were emitted by their own previous model before the mix is locked
- PRICE: $2,500/month, monthly.
- BUYERS: 200 (a slice, not a whole industry; not sourced).
- TAM: $2,500 x 12 x 200 = $6,000,000/yr.
- MECHANISM: recycle_ratio
- PAYER_DECISION: set_mix_cap
- Incumbent: Internal n-gram scripts; human-data vendors sell fresh labels, not a recycle ratio on the buyer's own model
- Free alternative: Open membership-inference scripts on a sample
- Data source (<90 days): The lab's previous-model samples and the candidate mix, both already on disk; a 90-day sample is enough to score the ratio
- Aha: Tokens invoiced as new are often the last model's own output, and that recycle ratio is not a line on the data bill.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.06. VS tail.

### 33. Queue withdrawal odds

- Session 7 / memo. Tail probability p_novel=0.04 (kept only if < 0.10).
- PAYER: Site teams optioning land for AI campuses against a grid interconnection queue (about 200 teams)
- DECISION: Which queue position to pay for, given the odds that nearby megawatts withdraw
- PRICE: $2,500/month, monthly.
- BUYERS: 200 (a slice, not a whole industry; not sourced).
- TAM: $2,500 x 12 x 200 = $6,000,000/yr.
- MECHANISM: withdrawal_odds
- PAYER_DECISION: option_or_walk
- Incumbent: Project-based consultant studies
- Free alternative: The raw queue spreadsheet from the grid operator
- Data source (<90 days): Public interconnection queues, updated often enough that 90 days backtests withdrawals
- Aha: Most queued megawatts withdraw; the spreadsheet does not compute withdrawal odds by node.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.04. MeMo clock: queue study deadlines. Repeat file per node, same method every month.

### 34. Realized cascade savings

- Session 8 / coi. Tail probability p_novel=0.08 (kept only if < 0.10).
- PAYER: Platform leads who were told a model cascade would cut their bill (about 1,000)
- DECISION: Keep the cascade or rip it out, based on savings actually realized on their traffic
- PRICE: $500/month, monthly.
- BUYERS: 1,000 (a slice, not a whole industry; not sourced).
- TAM: $500 x 12 x 1,000 = $6,000,000/yr.
- MECHANISM: realized_cascade
- PAYER_DECISION: keep_or_rip_cascade
- Incumbent: The paper's promised percentage, and routers that do not report realized savings against that promise
- Free alternative: Trust the paper
- Data source (<90 days): Their traffic logs for 90 days, scored against the price of the models they actually called
- Aha: The paper's savings assume a cascade you may not have run; the missing record is the savings on your traffic.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.08. Chain link: FrugalGPT (Chen et al.). Insight: a cited saving is not an invoice.
- Novelty caution (not a gate): Routers sell the cascade. Few sell the after-the-fact savings against the paper's claim.

### 35. Trace-backed provider credit

- Session 4 / sit. Tail probability p_novel=0.05 (kept only if < 0.10).
- PAYER: Accounts payable managers at companies disputing token invoices with model providers (about 1,000)
- DECISION: Whether to request a credit for overbilled tokens, using the trace as the attachment
- PRICE: $500/month, monthly.
- BUYERS: 1,000 (a slice, not a whole industry; not sourced).
- TAM: $500 x 12 x 1,000 = $6,000,000/yr.
- MECHANISM: credit_attachment
- PAYER_DECISION: request_or_drop_credit
- Incumbent: A support ticket with no attached trace
- Free alternative: Email the provider and wait
- Data source (<90 days): Traces plus invoices the buyer already stores
- Aha: The debug trace already proves the overbill; it just never reaches the person who pays the invoice.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.05. SIT task unification: the trace gains a second job as the credit attachment. This is a provider-invoice credit, not a card dispute.

### 36. Delivered GPU-hour index

- Session 6 / analogical. Tail probability p_novel=0.04 (kept only if < 0.10).
- PAYER: Buyers who write GPU capacity contracts off a reference print rather than a tweet (about 600 desks)
- DECISION: Which SKU's index to write into this month's contract
- PRICE: $800/month, monthly.
- BUYERS: 600 (a slice, not a whole industry; not sourced).
- TAM: $800 x 12 x 600 = $5,760,000/yr.
- MECHANISM: sku_hour_index
- PAYER_DECISION: write_contract_off_index
- Incumbent: Comparison sites that show asks inside one market
- Free alternative: Check three websites
- Data source (<90 days): Public asks plus contributed fill prints; five desks over 90 days start the series
- Aha: There is no freight index for a delivered GPU-hour, so contracts float on anecdotes.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.04. Analogy: Baltic freight index. Break: GPUs are not fungible. Survives by publishing one index per SKU, not one number for 'GPUs'.

### 37. Self-written GPU receipt

- Session 5 / autotriz. Tail probability p_novel=0.03 (kept only if < 0.10).
- PAYER: Equipment-finance and private-credit desks that advance against GPU fleets (about 120 desks)
- DECISION: What advance rate to set on a fleet when the borrower's own utilization screen is the collateral report
- PRICE: $4,000/month, monthly.
- BUYERS: 120 (a slice, not a whole industry; not sourced).
- TAM: $4,000 x 12 x 120 = $5,760,000/yr.
- MECHANISM: self_meter_receipt
- PAYER_DECISION: set_advance_rate
- Incumbent: Borrower-reported utilization
- Free alternative: Trust the borrower
- Data source (<90 days): A self-meter log the lender requires; five borrowers can share 90 days in a pilot
- Aha: The chip can write its own work receipt for the lender, so the borrower's screen stops being the collateral report.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.03. AutoTRIZ principle 25 (self-service) from matrix cell measurement-accuracy×productivity = [25, 31]. The meter is written by the object, not by an extra probe farm that would steal cycles.

### 38. Last-run dollar ratio

- Session 8 / coi. Tail probability p_novel=0.06 (kept only if < 0.10).
- PAYER: Lab budget owners splitting the next marginal dollar between compute and data (about 150)
- DECISION: Send the next dollar to GPUs or to a data purchase
- PRICE: $3,000/month, monthly.
- BUYERS: 150 (a slice, not a whole industry; not sourced).
- TAM: $3,000 x 12 x 150 = $5,400,000/yr.
- MECHANISM: dollar_ratio
- PAYER_DECISION: allocate_next_dollar
- Incumbent: An internal science memo that cites scaling-law papers and does not show last run's actual dollar split
- Free alternative: Read Kaplan or Hoffmann and guess
- Data source (<90 days): The last 90 days of GPU invoices and data invoices, which finance already has
- Aha: The papers prescribe a ratio; nobody keeps the actual dollar ratio of the last run in one place.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.06. Chain link: Kaplan scaling laws and Hoffmann Chinchilla. Insight: the optimal mix is an accounting fact, not only a formula.

### 39. Traffic oscillation diary

- Session 5 / autotriz. Tail probability p_novel=0.06 (kept only if < 0.10).
- PAYER: Inference buyers who can move a thin slice of traffic between two APIs (about 900)
- DECISION: How large a periodic slice to oscillate so a silent quality drop is visible before the invoice is
- PRICE: $500/month, monthly.
- BUYERS: 900 (a slice, not a whole industry; not sourced).
- TAM: $500 x 12 x 900 = $5,400,000/yr.
- MECHANISM: oscillation_diary
- PAYER_DECISION: set_oscillation_slice
- Incumbent: A static traffic split that never moves
- Free alternative: Flip a flag by hand when someone complains
- Data source (<90 days): The buyer's own traffic tags and the two providers' public prices
- Aha: A small periodic vibration in traffic reveals a provider change that a fixed split hides.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.06. AutoTRIZ principle 18 (mechanical vibration), same cell [14, 18, 19].
- Novelty caution (not a gate): Canary releases are common. The diary ties each oscillation to dollars, which the canary chart does not.

### 40. Locale-orphan token spend

- Session 1 / vs. Tail probability p_novel=0.08 (kept only if < 0.10).
- PAYER: Lab budget owners who allocate pretraining dollars across languages (about 220)
- DECISION: Drop languages the shipped product will never bill before the next mix is purchased
- PRICE: $2,000/month, monthly.
- BUYERS: 220 (a slice, not a whole industry; not sourced).
- TAM: $2,000 x 12 x 220 = $5,280,000/yr.
- MECHANISM: locale_spend_ledger
- PAYER_DECISION: cut_locale_spend
- Incumbent: Academic crawl language-ID papers; no product maps those shares onto a product's billing locales
- Free alternative: Run fastText language ID on one sample and guess
- Data source (<90 days): Public crawl language statistics plus the lab's own locale list, both obtainable in days
- Aha: Pretrain dollars follow token counts, not the locales the product actually charges for.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.08. VS tail.

### 41. Watt-clipped SKU derate

- Session 2 / vs_cot. Tail probability p_novel=0.06 (kept only if < 0.10).
- PAYER: Neocloud and regional GPU operators deciding whether a rack is sellable at nameplate (about 120 operators)
- DECISION: Derate the SKU before it is sold, when power or cooling clips the clocks
- PRICE: $3,500/month, monthly.
- BUYERS: 120 (a slice, not a whole industry; not sourced).
- TAM: $3,500 x 12 x 120 = $5,040,000/yr.
- MECHANISM: sku_derate_file
- PAYER_DECISION: derate_before_sale
- Incumbent: The operator's own BMC view, which is not a sellable cross-fleet derate file
- Free alternative: nvidia-smi on one server
- Data source (<90 days): Power-cap and clock logs the operator already collects; five operators can share 90 days
- Aha: A sold GPU-hour can be electrically clipped, so the buyer bought a slower chip than the SKU name.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.06. VS-CoT. Payer is the seller who eats refunds and chargebacks when buyers notice.

### 42. Checkpoint egress toll

- Session 2 / vs_cot. Tail probability p_novel=0.08 (kept only if < 0.10).
- PAYER: Training leads who move checkpoints between regions or clouds (about 800 teams)
- DECISION: Train where the GPUs are cheap or where the checkpoint already sits
- PRICE: $500/month, monthly.
- BUYERS: 800 (a slice, not a whole industry; not sourced).
- TAM: $500 x 12 x 800 = $4,800,000/yr.
- MECHANISM: egress_toll
- PAYER_DECISION: place_the_run
- Incumbent: Cloud price calculators that price egress per gigabyte and ignore how often a checkpoint is rewritten
- Free alternative: Read one cloud pricing page
- Data source (<90 days): Public egress cards plus checkpoint-size logs the training job already writes
- Aha: The cheap GPU region becomes the expensive region once every save has to move.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.08. VS-CoT.

### 43. Commit sublet clearing

- Session 10 / provocateur. Tail probability p_novel=0.03 (kept only if < 0.10).
- PAYER: Finance and infra seats at firms that hold annual GPU commits they cannot fill (about 400 seats)
- DECISION: Sublet the idle committed hours or eat them
- PRICE: $1,000/month, monthly.
- BUYERS: 400 (a slice, not a whole industry; not sourced).
- TAM: $1,000 x 12 x 400 = $4,800,000/yr.
- MECHANISM: commit_sublet
- PAYER_DECISION: sublet_or_eat
- Incumbent: The cloud's marketplace, which resells the cloud's inventory, not the customer's unused commit
- Free alternative: A message in a chat community
- Data source (<90 days): Commit balances the buyer already sees, plus a 90-day record of hours with no job
- Aha: The reserved hour expires, and the cloud will not resell your unused commit for you.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.03. Lens remove: delete the cloud as the reseller of your own idle commit. What remains is a clearing record between commit holders.
- Novelty caution (not a gate): Owners already list spare cards on marketplaces. They do not clear unused cloud commits.

### 44. Loader deadhead hours

- Session 3 / rd. Tail probability p_novel=0.05 (kept only if < 0.10).
- PAYER: Training platform leads deciding whether to rent more GPUs (about 400)
- DECISION: Buy more GPUs or fix the data loader, once waiting-on-data hours are separated from working hours
- PRICE: $1,000/month, monthly.
- BUYERS: 400 (a slice, not a whole industry; not sourced).
- TAM: $1,000 x 12 x 400 = $4,800,000/yr.
- MECHANISM: deadhead_hours
- PAYER_DECISION: buy_gpus_or_fix_loader
- Incumbent: Per-cluster system metrics that mark a GPU busy while it waits on the loader
- Free alternative: One profile on one job
- Data source (<90 days): Dataloader timestamps the job already emits
- Aha: Hours marked utilized are often the GPU waiting on data, which is deadhead billed as a loaded mile.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.05. RD decode: deadhead freight.
- Novelty caution (not a gate): DCGM-class metrics exist inside one cluster. The economic split of deadhead versus loaded is the product.

### 45. Start-hour power gate

- Session 8 / coi. Tail probability p_novel=0.05 (kept only if < 0.10).
- PAYER: Facilities leads at labs that choose when a training run may start (about 80 leads with a real power decision)
- DECISION: Start the run in a cheap power window or burn firm power now
- PRICE: $5,000/month, monthly.
- BUYERS: 80 (a slice, not a whole industry; not sourced).
- TAM: $5,000 x 12 x 80 = $4,800,000/yr.
- MECHANISM: start_hour_gate
- PAYER_DECISION: start_or_delay_run
- Incumbent: The utility bill, which arrives after the run
- Free alternative: Read the tariff PDF
- Data source (<90 days): Public tariffs plus run power logs the facility already meters
- Aha: Energy papers count joules after the run; the purchase is whether this hour is cheap enough to start.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.05. Chain link: Patterson and coauthors on the energy of training. Insight: energy is priced by the hour, not by the paper's average.

### 46. Double-listed rack fingerprint

- Session 2 / vs_cot. Tail probability p_novel=0.04 (kept only if < 0.10).
- PAYER: Multi-cloud GPU buyers who can be invoiced by two vendors for one physical node (about 400 procurement seats)
- DECISION: Refuse a second contract when the nodes are the same machines
- PRICE: $900/month, monthly.
- BUYERS: 400 (a slice, not a whole industry; not sourced).
- TAM: $900 x 12 x 400 = $4,320,000/yr.
- MECHANISM: rack_fingerprint
- PAYER_DECISION: refuse_overlapping_contract
- Incumbent: Vendor attestation; no cross-vendor fingerprint file
- Free alternative: Traceroute one box once
- Data source (<90 days): Latency and clock fingerprints from probes the buyer already runs; 90 days of overlaps is the backtest
- Aha: Two invoices can be one rack, and each vendor's portal is built not to show the other invoice.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.04. VS-CoT.

### 47. Permit versus GPU-load water

- Session 7 / memo. Tail probability p_novel=0.06 (kept only if < 0.10).
- PAYER: Buyers signing leases on halls marketed for AI load (about 300 buyers)
- DECISION: Trust the cooling and water claim attached to the lease
- PRICE: $1,200/month, monthly.
- BUYERS: 300 (a slice, not a whole industry; not sourced).
- TAM: $1,200 x 12 x 300 = $4,320,000/yr.
- MECHANISM: permit_load_gap
- PAYER_DECISION: sign_or_walk_lease
- Incumbent: Marketing PDFs and general facility certifications
- Free alternative: Read the city water-permit PDF alone
- Data source (<90 days): Public water permits and utility cases, joinable to the lease claim within 90 days
- Aha: The permit is for the building that was approved, not for the GPU load the lease now assumes.
- Kill test: Five named payers share 90 days of the record; kill unless at least two of the five prepay for the next month.
- Gate score: 10.0/10. Verification: not_run.
- Note: p_novel=0.06. MeMo: the record-keeper is the city, the payer is the offtaker, and they are not the same party.
