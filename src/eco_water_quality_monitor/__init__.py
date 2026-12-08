"""Evaluate sensor readings against explicitly configured ranges."""

from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class Reading:
    ph: float
    turbidity_ntu: float
    conductivity_us_cm: float


@dataclass(frozen=True)
class Range:
    minimum: float
    maximum: float


@dataclass(frozen=True)
class Evaluation:
    acceptable: bool
    out_of_range: tuple[str, ...]


def evaluate(reading: Reading, limits: dict[str, Range]) -> Evaluation:
    """Identify measurements outside configured inclusive ranges."""
    values = {
        "ph": reading.ph,
        "turbidity_ntu": reading.turbidity_ntu,
        "conductivity_us_cm": reading.conductivity_us_cm,
    }
    if set(limits) != set(values):
        raise ValueError("limits must define exactly ph, turbidity_ntu, conductivity_us_cm")
    out_of_range: list[str] = []
    for name, value in values.items():
        bounds = limits[name]
        if not isfinite(value) or not isfinite(bounds.minimum) or not isfinite(bounds.maximum):
            raise ValueError(f"{name} and its limits must be finite")
        if bounds.minimum > bounds.maximum:
            raise ValueError(f"invalid limits for {name}")
        if not bounds.minimum <= value <= bounds.maximum:
            out_of_range.append(name)
    return Evaluation(not out_of_range, tuple(out_of_range))
