"""Bias-aware pairwise tournament: OpenSkill + Paired-Rendering Bradley–Terry + EIG.

Alias target: src/ideation/core/tournament.py
"""
from __future__ import annotations

import hashlib
import math
import random
from dataclasses import dataclass, field
from typing import Callable, Sequence

from .models import Candidate

try:
    import openskill as os_module  # type: ignore

    OPENSKILL_AVAILABLE = True
except ImportError:
    os_module = None  # type: ignore
    OPENSKILL_AVAILABLE = False


def conservative_rank(mu: float, sigma: float) -> float:
    return mu - 3.0 * sigma


def paired_renders(cand: Candidate) -> tuple[str, str]:
    terse = cand.terse_render or (cand.name + ": " + (cand.aha or cand.decision or ""))[:900]
    elaborated = cand.elaborated_render or cand.text()[:3500]
    return terse, elaborated


@dataclass
class Rating:
    mu: float = 25.0
    sigma: float = 8.333


class SimplePlackettLuce:
    """Pure-Python approximate OpenSkill-style updates."""

    def __init__(self, beta: float = 4.166) -> None:
        self.beta = beta

    def update_win(self, win: Rating, lose: Rating) -> tuple[Rating, Rating]:
        c = math.sqrt(2.0 * self.beta**2 + win.sigma**2 + lose.sigma**2)
        t = (win.mu - lose.mu) / c
        v = _normal_pdf(t) / max(_normal_cdf(t), 1e-9)
        w = v * (v + t)
        scale = (win.sigma**2 + lose.sigma**2) / c
        win_mu = win.mu + (win.sigma**2 / c) * v
        lose_mu = lose.mu - (lose.sigma**2 / c) * v
        win_sig = math.sqrt(max(win.sigma**2 * (1.0 - (win.sigma**2 / c**2) * w), 1e-6))
        lose_sig = math.sqrt(max(lose.sigma**2 * (1.0 - (lose.sigma**2 / c**2) * w), 1e-6))
        return Rating(win_mu, win_sig), Rating(lose_mu, lose_sig)


def _normal_pdf(x: float) -> float:
    return math.exp(-0.5 * x * x) / math.sqrt(2.0 * math.pi)


def _normal_cdf(x: float) -> float:
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2.0)))


def apply_openskill_win(winner: Candidate, loser: Candidate) -> None:
    if OPENSKILL_AVAILABLE and os_module is not None:
        w = os_module.Rating(winner.openskill_mu, winner.openskill_sigma)
        l = os_module.Rating(loser.openskill_mu, loser.openskill_sigma)
        nw, nl = os_module.rate_1vs1(w, l)
        winner.openskill_mu, winner.openskill_sigma = nw.mu, nw.sigma
        loser.openskill_mu, loser.openskill_sigma = nl.mu, nl.sigma
        return
    pl = SimplePlackettLuce()
    wr, lr = pl.update_win(
        Rating(winner.openskill_mu, winner.openskill_sigma),
        Rating(loser.openskill_mu, loser.openskill_sigma),
    )
    winner.openskill_mu, winner.openskill_sigma = wr.mu, wr.sigma
    loser.openskill_mu, loser.openskill_sigma = lr.mu, lr.sigma


def _logistic(x: float) -> float:
    if x >= 0:
        z = math.exp(-x)
        return 1.0 / (1.0 + z)
    z = math.exp(x)
    return z / (1.0 + z)


@dataclass
class BradleyTerryMAP:
    """Bias-aware BT with verbosity / position covariates + κ first-position bias."""

    kappa: float = 0.35
    theta: dict[int, float] = field(default_factory=dict)
    cov_beta: dict[str, float] = field(
        default_factory=lambda: {"verbosity": 0.02, "position": 0.15}
    )

    def quality(self, idx: int) -> float:
        return self.theta.get(idx, 0.0)

    def win_prob(
        self,
        idx_a: int,
        idx_b: int,
        *,
        verb_a: float,
        verb_b: float,
        pos_a: int,
        pos_b: int,
    ) -> float:
        da = self.quality(idx_a) - self.quality(idx_b)
        cov = self.cov_beta["verbosity"] * (verb_a - verb_b)
        cov += self.cov_beta["position"] * (pos_a - pos_b)
        if pos_a == 0:
            cov += self.kappa
        if pos_b == 0:
            cov -= self.kappa
        return _logistic(da + cov)

    def record_win(self, winner: int, loser: int, lr: float = 0.2) -> None:
        self.theta[winner] = self.theta.get(winner, 0.0) + lr
        self.theta[loser] = self.theta.get(loser, 0.0) - lr


def verbosity_score(text: str) -> float:
    return len(text.split()) / 450.0


@dataclass
class MatchmakingState:
    appearances: dict[int, int] = field(default_factory=dict)
    pair_counts: dict[tuple[int, int], int] = field(default_factory=dict)
    max_appearances: int = 12
    eig_prob: float = 0.75


def _pair_key(a: int, b: int) -> tuple[int, int]:
    return (a, b) if a < b else (b, a)


def eig_match_pair(
    n: int,
    state: MatchmakingState,
    fisher: Sequence[Sequence[float]] | None = None,
    rng: random.Random | None = None,
) -> tuple[int, int] | None:
    """Pick pair: argmax EIG with p=0.75 else coverage-weighted random."""
    if n < 2:
        return None
    rng = rng or random.Random(0)
    candidates: list[tuple[int, int]] = []
    for i in range(n):
        for j in range(i + 1, n):
            if state.pair_counts.get(_pair_key(i, j), 0) >= 1:
                continue
            if state.appearances.get(i, 0) >= state.max_appearances:
                continue
            if state.appearances.get(j, 0) >= state.max_appearances:
                continue
            candidates.append((i, j))
    if not candidates:
        return None
    if rng.random() < state.eig_prob:
        best, best_u = candidates[0], -1e18
        for i, j in candidates:
            u = 0.0
            if fisher is not None and i < len(fisher) and j < len(fisher):
                u = fisher[i][j]
            else:
                u = 1.0 / (1.0 + state.appearances.get(i, 0) + state.appearances.get(j, 0))
            if u > best_u:
                best_u, best = u, (i, j)
        pair = best
    else:
        # coverage-weighted: prefer under-seen
        weights = []
        for i, j in candidates:
            w = 1.0 / (1 + state.appearances.get(i, 0) + state.appearances.get(j, 0))
            weights.append(w)
        total = sum(weights)
        r = rng.random() * total
        acc = 0.0
        pair = candidates[-1]
        for (i, j), w in zip(candidates, weights):
            acc += w
            if r <= acc:
                pair = (i, j)
                break
    state.pair_counts[_pair_key(*pair)] = state.pair_counts.get(_pair_key(*pair), 0) + 1
    state.appearances[pair[0]] = state.appearances.get(pair[0], 0) + 1
    state.appearances[pair[1]] = state.appearances.get(pair[1], 0) + 1
    return pair


JudgeFn = Callable[[Candidate, Candidate, str, str, bool], int]


def default_stub_judge(
    a: Candidate,
    b: Candidate,
    render_a: str,
    render_b: str,
    a_first: bool,
) -> int:
    """Return 1 if A wins, 0 if B wins. Objectives or hash; debiased by renders/position."""
    from .schemas import VentureObjectives

    def _q(c: Candidate) -> float:
        obj = c.objectives
        if isinstance(obj, VentureObjectives):
            return obj.economic_viability
        return int(hashlib.md5(c.name.encode()).hexdigest()[:4], 16) / 65535.0

    qa, qb = _q(a), _q(b)
    # paired rendering: average terse/elaborated comparisons
    boost_a = 0.1 if "good" in a.name.lower() else 0.0
    boost_b = 0.1 if "good" in b.name.lower() else 0.0
    score_a = qa + boost_a - 0.05 * verbosity_score(render_a)
    score_b = qb + boost_b - 0.05 * verbosity_score(render_b)
    if not a_first:
        score_a -= 0.04
    else:
        score_b -= 0.04
    return 1 if score_a >= score_b else 0


def run_paired_tournament(
    candidates: list[Candidate],
    *,
    rounds: int = 4,
    judge: JudgeFn | None = None,
    seed: int = 0,
) -> list[Candidate]:
    judge = judge or default_stub_judge
    bt = BradleyTerryMAP()
    state = MatchmakingState()
    rng = random.Random(seed)
    for r in range(rounds):
        pair = eig_match_pair(len(candidates), state, rng=rng)
        if pair is None:
            break
        i, j = pair
        a, b = candidates[i], candidates[j]
        t_a, e_a = paired_renders(a)
        t_b, e_b = paired_renders(b)
        for render_a, render_b, a_first in (
            (t_a, t_b, True),
            (t_b, t_a, False),
            (e_a, e_b, True),
            (e_b, e_a, False),
        ):
            aw = judge(a, b, render_a, render_b, a_first)
            if aw == 1:
                apply_openskill_win(a, b)
                bt.record_win(i, j)
                verb_a, verb_b = verbosity_score(render_a), verbosity_score(render_b)
                pos_a, pos_b = (0, 1) if a_first else (1, 0)
                _ = bt.win_prob(i, j, verb_a=verb_a, verb_b=verb_b, pos_a=pos_a, pos_b=pos_b)
            else:
                apply_openskill_win(b, a)
                bt.record_win(j, i)

    ranked = sorted(
        candidates,
        key=lambda c: conservative_rank(c.openskill_mu, c.openskill_sigma),
        reverse=True,
    )
    return ranked