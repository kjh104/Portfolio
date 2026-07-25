"""portfolio/construct.py 로직 검증."""

import pandas as pd
import pytest

from src.portfolio.construct import portfolio_returns


def test_portfolio_returns_weighted_sum():
    returns_df = pd.DataFrame({
        "SPY": [0.01, 0.02],
        "BTC": [0.05, -0.03],
        "ETH": [0.04, 0.01],
    })
    weights = {"SPY": 0.8, "BTC": 0.2, "ETH": 0.0}
    result = portfolio_returns(returns_df, weights)
    expected = pd.Series([0.8 * 0.01 + 0.2 * 0.05, 0.8 * 0.02 + 0.2 * -0.03])
    pd.testing.assert_series_equal(result, expected)


def test_portfolio_returns_100_percent_single_asset_matches_asset():
    returns_df = pd.DataFrame({"SPY": [0.01, -0.02], "BTC": [0.1, 0.2], "ETH": [0.0, 0.0]})
    weights = {"SPY": 1.0, "BTC": 0.0, "ETH": 0.0}
    result = portfolio_returns(returns_df, weights)
    pd.testing.assert_series_equal(result, returns_df["SPY"], check_names=False)


def test_portfolio_returns_rejects_weights_not_summing_to_one():
    returns_df = pd.DataFrame({"SPY": [0.01], "BTC": [0.02]})
    with pytest.raises(ValueError):
        portfolio_returns(returns_df, {"SPY": 0.5, "BTC": 0.4})
