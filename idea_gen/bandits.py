"""Discounted-UCB and sliding-window UCB over (model_track, operator) arms.

Alias target: src/ideation/core/bandits.py
"""
from __future__ import annotations

import math
import random
from collections import deque
from dataclasses import dataclass, field


@dataclass
class ArmStats:
    n: int = 0
    discounted_sum: float = 0.0
    discounted_weight: float = 0.0

    @property
    def mean(self) -> float:
        if self.discounted_weight <= 0:
            return 0.0
        return self.discounted_sum / self.discounted_weight


class DiscountedUCB:
    """D-UCB with discount gamma (default 0.95 per MASTER_PLAN)."""

    def __init__(self, arms: list[str], gamma: float = 0.95, c: float = 1.0) -> None:
        self.arms = arms
        self.gamma = gamma
        self.c = c
        self.t = 0
        self.stats: dict[str, ArmStats] = {a: ArmStats() for a in arms}

    def select(self) -> str:
        self.t += 1
        for a in self.arms:
            st = self.stats[a]
            if st.n == 0:
                return a
        total_n = sum(s.n for s in self.stats.values())
        best_a, best_score = self.arms[0], -1e18
        for a in self.arms:
            st = self.stats[a]
            bonus = self.c * math.sqrt(math.log(max(1, total_n)) / st.n)
            score = st.mean + bonus
            if score > best_score:
                best_score, best_a = score, a
        return best_a

    def update(self, arm: str, reward: float) -> None:
        st = self.stats[arm]
        st.n += 1
        st.discounted_sum = self.gamma * st.discounted_sum + reward
        st.discounted_weight = self.gamma * st.discounted_weight + 1.0


class SlidingWindowUCB:
    def __init__(self, arms: list[str], window: int = 50, c: float = 1.0) -> None:
        self.arms = arms
        self.window = window
        self.c = c
        self.rewards: dict[str, deque[float]] = {a: deque(maxlen=window) for a in arms}
        self.t = 0

    def select(self) -> str:
        self.t += 1
        for a in self.arms:
            if not self.rewards[a]:
                return a
        n_tot = sum(len(self.rewards[a]) for a in self.arms)
        best_a, best_score = self.arms[0], -1e18
        for a in self.arms:
            rs = list(self.rewards[a])
            mean = sum(rs) / len(rs)
            bonus = self.c * math.sqrt(math.log(max(1, n_tot)) / len(rs))
            if mean + bonus > best_score:
                best_score = mean + bonus
                best_a = a
        return best_a

    def update(self, arm: str, reward: float) -> None:
        self.rewards[arm].append(reward)


def default_routing_arms() -> list[str]:
    tracks = ("local_openweight", "cloud_frontier")
    ops = ("vs", "rd", "autotriz", "sit", "coi")
    return [f"{t}:{o}" for t in tracks for o in ops]


def pick_operator_arm(bandit: DiscountedUCB, rng: random.Random | None = None) -> str:
    return bandit.select()


def reward_from_archive(delta_hv: float, verification_credit: float = 0.0) -> float:
    return max(-1.0, min(1.0, delta_hv + verification_credit))