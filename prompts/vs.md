# Verbalized Sampling (VS)

Generate {n} DIFFERENT candidate company ideas for the domain/angle below,
in one response. Do not converge on one shape; each candidate must differ in
payer, decision, or mechanism.

Domain/angle: {domain} — {angle}
Payer-first rule: every candidate starts from a named payer and a decision
that payer already spends money on. No technology-first ideas. No thin AI
wrapper: the product sold is a finished outcome, AI is backstage only.

For each candidate give: name; payer (named, enumerable); decision and what
happens if it is wrong; price and repeat rate; incumbent + free alternative;
data source obtainable in under 90 days; one-sentence aha.

After generating {n} candidates, estimate each candidate's probability of
being a genuinely novel, unowned seat (p_novel). KEEP only candidates with
p_novel < {p_threshold} (rare / unlikely to already exist); DISCARD the rest
and say why each discarded one is likely already owned. If fewer than 2
survive, generate a fresh batch with a different angle.
