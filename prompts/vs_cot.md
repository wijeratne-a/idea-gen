# Verbalized Sampling with Chain-of-Thought (VS-CoT)

Think step by step, out loud, BEFORE naming any idea:

1. Who spends money today on a decision in {domain}? Name the payer, the
   decision, the frequency, and the cost of getting it wrong.
2. What record, filing, or evidence does that decision leave behind, and who
   currently holds it? (If one platform holds the whole record, the seat is
   owned — say so and move on.)
3. What data does NOBODY collect or save today that would change that
   decision? (The uncaptured-data thesis: irreversible/expensive decision +
   uncollected data + a payer who already spends.)
4. Only now, generate {n} candidates, each with payer, decision, price,
   repeat rate, incumbent, free alternative, data source, and aha.

Then estimate p_novel for each candidate and KEEP only p_novel < {p_threshold},
as in VS. Show the reasoning chain for every kept candidate; a candidate with
no visible chain is discarded.
