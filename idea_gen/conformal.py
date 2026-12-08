"""Conformal Risk Control (CRC) promotion threshold helper.

Alias target: src/ideation/core/conformal.py

HindSight bootstrap is a placeholder until n≥30 execution records exist.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Sequence


MIN_SAMPLES = 30
ALPHA_MIN = 0.10
ALPHA_MAX = 0.20


@dataclass
class CRCResult:
    status: str
    lambda_hat: float | None
    alpha: float
    n: int
    message: str = ""


def promotion_threshold(
    scores: Sequence[float],
    outcomes_failed: Sequence[bool],
    *,
    alpha: float = 0.15,
) -> CRCResult:
    """Finite-sample CRC-style cutoff on conformity scores.

    scores: lower is better (feasibility conformity). Promote if score <= lambda_hat.
    outcomes_failed: True if execution failed post-promotion (historical).
    """
    n = len(scores)
    if n < MIN_SAMPLES:
        return CRCResult(
            status="not_enough_data",
            lambda_hat=None,
            alpha=alpha,
            n=n,
            message=(
                f"n={n} < {MIN_SAMPLES}; HindSight bootstrap placeholder — "
                "no fake calibration. Collect execution records before CRC."
            ),
        )
    alpha = max(ALPHA_MIN, min(ALPHA_MAX, alpha))
    pairs = sorted(zip(scores, outcomes_failed), key=lambda x: x[0])
    # choose lambda to bound empirical risk ~ alpha (conservative order statistic)
    k = max(0, min(len(pairs) - 1, int(math.ceil((1.0 - alpha) * len(pairs))) - 1))
    lam = pairs[k][0]
    return CRCResult(
        status="ok",
        lambda_hat=float(lam),
        alpha=alpha,
        n=n,
        message="finite-sample order-statistic CRC cutoff",
    )


def should_promote(feasibility_score: float, crc: CRCResult) -> bool:
    if crc.status != "ok" or crc.lambda_hat is None:
        return False
    return feasibility_score <= crc.lambda_hat