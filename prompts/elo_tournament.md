# Elo tournament (Graph-of-Thoughts aggregation)

You are the tournament judge for the candidate pool below. Candidates are
nodes in a Graph of Thoughts; debates are edges; Elo ratings are the
aggregation.

Candidates:
{candidates}

Rules:
- Run {rounds} rounds of pairwise debates. In each round, pair candidates
  with similar Elo ratings. For each pair, debate them head-to-head on:
  (1) payer clarity and enumerability, (2) defensibility of the seat,
  (3) incumbent/free-alternative strength, (4) validation cost of the kill
  test. The winner is the one that survives the harder question, not the
  one with the bigger TAM.
- Update Elo with K={k}, starting rating {start}. Show the rating change
  after each debate and one sentence saying why the winner won.
- Aggregation: the final ranking is by Elo, but any candidate that loses a
  debate on a HARD GATE (no payer, incumbent owns the seat, no record duty,
  cannot be validated) is ELIMINATED regardless of rating — Elo ranks
  survivors, it does not rescue kills.
- Output: ranked survivors with Elo, eliminated candidates with the debate
  that killed them, and the single strongest kill of the tournament.
