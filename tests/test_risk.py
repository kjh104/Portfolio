"""metrics/risk.py 계산 검증."""

import pandas as pd
import pytest

from src.metrics.risk import max_drawdown, sharpe_ratio, volatility


def test_volatility_zero_for_constant_returns():
    returns = pd.Series([0.01] * 10)
    assert volatility(returns) == pytest.approx(0.0, abs=1e-10)


def test_volatility_matches_manual_calculation():
    returns = pd.Series([0.01, -0.02, 0.03, -0.01, 0.02])
    expected = returns.std() * (252**0.5)
    assert volatility(returns) == pytest.approx(expected)


def test_sharpe_ratio_zero_when_volatility_zero():
    returns = pd.Series([0.01] * 10)
    assert sharpe_ratio(returns) == 0.0


def test_max_drawdown_known_case():
    # 가치가 1 -> 1.2(고점) -> 0.9 -> 1.1 로 변할 때, 고점(1.2) 대비 최대 낙폭은 -25%.
    returns = pd.Series([0.2, -0.25, 0.2222222222222222])
    result = max_drawdown(returns)
    assert result == pytest.approx(-0.25, rel=1e-3)
