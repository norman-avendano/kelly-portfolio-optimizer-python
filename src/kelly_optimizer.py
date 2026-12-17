"""Motor cuantitativo del Criterio de Kelly para dimensionamiento de portafolios.

Implementación limpia con tipado estricto y cero dependencias externas,
diseñada para validación estadística y gestión disciplinada de riesgo.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class AssetOpportunity:
    """Representa una oportunidad cuantitativa con probabilidad y ratio ganancia/pérdida."""

    symbol: str
    win_probability: float  # p en (0, 1)
    payoff_ratio: float     # b > 0 (ganancia neta por unidad arriesgada)


def kelly_fraction(
    win_probability: float,
    payoff_ratio: float,
    fractional_multiplier: float = 0.5,
    max_allocation: float = 0.25,
) -> float:
    """Calcula la fracción óptima de capital según el Criterio de Kelly.

    Args:
        win_probability: Probabilidad estimada de éxito (0 < p < 1).
        payoff_ratio: Relación ganancia/pérdida neta (b > 0).
        fractional_multiplier: Factor fraccional (ej. 0.5 para Half-Kelly).
        max_allocation: Techo máximo de asignación por activo (ej. 0.25 = 25%).

    Returns:
        Fracción de capital recomendada entre 0.0 y max_allocation.
    """
    if not (0.0 < win_probability < 1.0):
        raise ValueError("win_probability debe estar estrictamente entre 0 y 1.")
    if payoff_ratio <= 0.0:
        raise ValueError("payoff_ratio debe ser mayor que 0.")
    if not (0.0 < fractional_multiplier <= 1.0):
        raise ValueError("fractional_multiplier debe estar en (0, 1].")
    if not (0.0 < max_allocation <= 1.0):
        raise ValueError("max_allocation debe estar en (0, 1].")

    loss_probability = 1.0 - win_probability
    raw_kelly = (win_probability * payoff_ratio - loss_probability) / payoff_ratio
    if raw_kelly <= 0.0:
        return 0.0

    adjusted = raw_kelly * fractional_multiplier
    return round(min(adjusted, max_allocation), 6)


def allocate_portfolio(
    opportunities: list[AssetOpportunity],
    fractional_multiplier: float = 0.5,
    max_single_allocation: float = 0.25,
    max_total_exposure: float = 1.0,
) -> dict[str, float]:
    """Asigna pesos a un portafolio aplicando Kelly fraccional y normalización de exposición."""
    raw_weights = {
        op.symbol: kelly_fraction(
            op.win_probability,
            op.payoff_ratio,
            fractional_multiplier=fractional_multiplier,
            max_allocation=max_single_allocation,
        )
        for op in opportunities
    }

    total = sum(raw_weights.values())
    if total > max_total_exposure and total > 0.0:
        scale = max_total_exposure / total
        return {sym: round(w * scale, 6) for sym, w in raw_weights.items()}
    return raw_weights


if __name__ == "__main__":
    synthetic_assets = [
        AssetOpportunity(symbol="ASSET_A", win_probability=0.58, payoff_ratio=1.4),
        AssetOpportunity(symbol="ASSET_B", win_probability=0.52, payoff_ratio=1.8),
        AssetOpportunity(symbol="ASSET_C", win_probability=0.40, payoff_ratio=1.1),
        AssetOpportunity(symbol="ASSET_D", win_probability=0.62, payoff_ratio=1.2),
    ]
    weights = allocate_portfolio(synthetic_assets, fractional_multiplier=0.5, max_single_allocation=0.25)
    print("Asignación óptima (Half-Kelly sobre datos sintéticos):")
    for sym, weight in weights.items():
        print(f"  - {sym}: {weight * 100:.2f}%")
    print(f"  - Efectivo / Reserva: {(1.0 - sum(weights.values())) * 100:.2f}%")
