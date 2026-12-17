"""Pruebas unitarias para el motor cuantitativo del Criterio de Kelly."""
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from kelly_optimizer import AssetOpportunity, allocate_portfolio, kelly_fraction  # noqa: E402


def test_kelly_positive_edge_full():
    # p=0.6, b=1.0 => f* = (0.6*1 - 0.4)/1 = 0.20
    assert kelly_fraction(0.6, 1.0, fractional_multiplier=1.0, max_allocation=1.0) == 0.2


def test_kelly_half_fractional_reduces_volatility():
    assert kelly_fraction(0.6, 1.0, fractional_multiplier=0.5, max_allocation=1.0) == 0.1


def test_kelly_negative_edge_returns_zero():
    # Esperanza negativa => nunca asignar capital
    assert kelly_fraction(0.40, 1.0) == 0.0


def test_kelly_respects_max_allocation_cap():
    assert kelly_fraction(0.90, 3.0, fractional_multiplier=1.0, max_allocation=0.25) == 0.25


def test_allocate_portfolio_normalizes_total_exposure():
    ops = [
        AssetOpportunity("A", 0.80, 2.0),
        AssetOpportunity("B", 0.80, 2.0),
        AssetOpportunity("C", 0.80, 2.0),
        AssetOpportunity("D", 0.80, 2.0),
        AssetOpportunity("E", 0.80, 2.0),
    ]
    weights = allocate_portfolio(ops, fractional_multiplier=1.0, max_single_allocation=0.30, max_total_exposure=1.0)
    assert round(sum(weights.values()), 5) <= 1.0
    assert all(w > 0 for w in weights.values())


def test_invalid_inputs_raise_value_error():
    with pytest.raises(ValueError):
        kelly_fraction(1.2, 1.0)
    with pytest.raises(ValueError):
        kelly_fraction(0.5, -1.0)
