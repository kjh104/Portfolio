"""metrics/returns.py 계산 검증."""

import pandas as pd
import pytest

from src.metrics.returns import cagr, cumulative_return, daily_returns


def test_daily_returns():
    prices = pd.Series([100, 110, 121])
    result = daily_returns(prices)
    expected = pd.Series([0.1, 0.1], index=[1, 2])
    pd.testing.assert_series_equal(result, expected)


def test_cumulative_return():
    returns = pd.Series([0.1, 0.1])
    result = cumulative_return(returns)
    expected = pd.Series([0.1, 0.21])
    pd.testing.assert_series_equal(result, expected)


def test_cagr_matches_known_growth_rate():
    # 매 기간 10%씩 2개 기간 성장 = 총 21% 성장.
    # periods_per_year=2로 잡으면 1년치 데이터이므로 CAGR은 총성장률(21%)과 같아야 한다.
    returns = pd.Series([0.1, 0.1])
    result = cagr(returns, periods_per_year=2)
    assert result == pytest.approx(0.21)


def test_cagr_empty_returns_zero():
    assert cagr(pd.Series([], dtype=float)) == 0.0
