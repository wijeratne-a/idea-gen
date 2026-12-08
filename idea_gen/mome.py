"""Per-cell MOME Pareto fronts over VentureObjectives vector.

Alias target: src/ideation/core/mome_archive.py
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Sequence

from .models import Candidate
from .schemas import OBJECTIVE_FIELDS, VentureObjectives

try:
    from pymoo.indicators.hv import HV  # type: ignore

    PYMOO_AVAILABLE = True
except ImportError:
    HV = None  # type: ignore
    PYMOO_AVAILABLE = False


def _objectives_vector(cand: Candidate) -> tuple[float, ...]:
    obj = cand.objectives
    if obj is None:
        return VentureObjectives().as_vector()
    if isinstance(obj, VentureObjectives):
        return obj.as_vector()
    if isinstance(obj, dict):
        return VentureObjectives(**obj).as_vector()
    if isinstance(obj, (list, tuple)) and len(obj) == len(OBJECTIVE_FIELDS):
        return tuple(float(x) for x in obj)
    return VentureObjectives().as_vector()


def dominates(a: Sequence[float], b: Sequence[float]) -> bool:
    """True if a weakly dominates b (maximize all objectives)."""
    if len(a) != len(b):
        return False
    ge = all(x >= y for x, y in zip(a, b))
    gt = any(x > y for x, y in zip(a, b))
    return ge and gt


@dataclass
class ParetoEntry:
    candidate: Candidate
    objectives: tuple[float, ...]
    fitness: float = 0.0


@dataclass
class CellParetoFront:
    """Non-dominated occupants for one archive cell."""

    occupants: list[ParetoEntry] = field(default_factory=list)

    def try_insert(self, cand: Candidate, fitness: float = 0.0) -> str:
        vec = _objectives_vector(cand)
        entry = ParetoEntry(candidate=cand, objectives=vec, fitness=fitness)
        # Dominance check vs occupants
        for occ in list(self.occupants):
            if dominates(occ.objectives, vec):
                return "rejected"
        self.occupants = [
            occ for occ in self.occupants if not dominates(vec, occ.objectives)
        ]
        self.occupants.append(entry)
        return "elite"

    def hypervolume(self, ref: Sequence[float] | None = None) -> float:
        if not self.occupants:
            return 0.0
        if ref is None:
            ref = tuple(0.0 for _ in self.occupants[0].objectives)
        pts = [list(e.objectives) for e in self.occupants]
        if PYMOO_AVAILABLE and HV is not None:
            ind = HV(ref_point=list(ref))
            return float(ind(pts))
        return _hypervolume_pure(pts, ref)


def _hypervolume_pure(pts: list[list[float]], ref: Sequence[float]) -> float:
    """Low-dimensional hypervolume via recursive slicing (stdlib fallback)."""
    if not pts:
        return 0.0
    d = len(ref)
    if d == 1:
        return max(max(p[0] - ref[0], 0.0) for p in pts)
    total = 0.0
    pts_sorted = sorted(pts, key=lambda p: p[0])
    for i, p in enumerate(pts_sorted):
        x_low = ref[0] if i == 0 else pts_sorted[i - 1][0]
        width = max(p[0] - x_low, 0.0)
        if width <= 0:
            continue
        sub_ref = list(ref[1:])
        sub_pts = [q[1:] for q in pts_sorted[i:] if q[0] >= p[0]]
        if sub_pts:
            total += width * _hypervolume_pure(sub_pts, sub_ref)
    return total


class MomeArchive:
    """Map cell_id → local Pareto front."""

    def __init__(self) -> None:
        self.cells: dict[int | tuple[str, str], CellParetoFront] = {}

    def cell_key(self, cand: Candidate, fallback: tuple[str, str] | None = None) -> int | tuple[str, str]:
        if cand.cvt_cell_id is not None:
            return int(cand.cvt_cell_id)
        if fallback is not None:
            return fallback
        return 0

    def insert(
        self,
        cand: Candidate,
        fitness: float = 0.0,
        *,
        map_key: tuple[str, str] | None = None,
    ) -> str:
        key = self.cell_key(cand, map_key)
        if key not in self.cells:
            self.cells[key] = CellParetoFront()
        return self.cells[key].try_insert(cand, fitness)

    def moqd_hypervolume(self, ref: Sequence[float] | None = None) -> float:
        return sum(cell.hypervolume(ref) for cell in self.cells.values())

    def n_occupants(self) -> int:
        return sum(len(c.occupants) for c in self.cells.values())


def stub_objectives_from_fitness(fitness: float) -> VentureObjectives:
    """Derive a simple objectives vector from gate fitness for wiring."""
    f = max(0.0, min(1.0, fitness / 10.0))
    return VentureObjectives(
        novelty_distance=f * 0.9,
        bayesian_surprise=0.1 + f * 0.2,
        technical_feasibility=0.3 + f * 0.5,
        economic_viability=f,
        defensibility_moat=0.2 + f * 0.4,
    )