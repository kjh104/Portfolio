"""analysis/backtest.py 계산 검증."""

import pandas as pd

from src.analysis.backtest import run_backtest, run_backtest_by_period


def test_run_backtest_returns_expected_columns_and_index():
    returns_df = pd.DataFrame({
        "SPY": [0.01, -0.01, 0.02, 0.00, 0.01],
        "BTC": [0.05, -0.04, 0.03, -0.02, 0.06],
        "ETH": [0.04, -0.03, 0.02, -0.01, 0.05],
    })
    portfolios = {
        "A": {"SPY": 1.0, "BTC": 0.0, "ETH": 0.0},
        "B": {"SPY": 0.8, "BTC": 0.2, "ETH": 0.0},
    }
    result = run_backtest(returns_df, portfolios, periods_per_year=252)

    assert list(result.index) == ["A", "B"]
    assert list(result.columns) == ["CAGR", "Volatility", "Sharpe", "Max Drawdown"]
    assert result["Max Drawdown"].max() <= 0


def test_run_backtest_higher_crypto_weight_increases_volatility():
    # BTC가 SPY보다 변동성이 훨씬 큰 합성 데이터에서, 크립토 비중이 높을수록
    # 포트폴리오 변동성도 커져야 한다.
    returns_df = pd.DataFrame({
        "SPY": [0.001, -0.001, 0.002, -0.002, 0.001] * 20,
        "BTC": [0.05, -0.06, 0.04, -0.05, 0.06] * 20,
        "ETH": [0.0] * 100,
    })
    portfolios = {
        "low": {"SPY": 0.95, "BTC": 0.05, "ETH": 0.0},
        "high": {"SPY": 0.7, "BTC": 0.3, "ETH": 0.0},
    }
    result = run_backtest(returns_df, portfolios, periods_per_year=252)
    assert result.loc["high", "Volatility"] > result.loc["low", "Volatility"]


def test_run_backtest_by_period_splits_into_two_halves():
    returns_df = pd.DataFrame({
        "SPY": [0.01, -0.01, 0.02, 0.00, 0.01, 0.00, 0.01, -0.02],
        "BTC": [0.05, -0.04, 0.03, -0.02, 0.06, -0.01, 0.02, 0.01],
        "ETH": [0.04, -0.03, 0.02, -0.01, 0.05, -0.02, 0.03, 0.00],
    })
    portfolios = {"A": {"SPY": 1.0, "BTC": 0.0, "ETH": 0.0}}
    result = run_backtest_by_period(returns_df, portfolios, periods_per_year=252)

    assert set(result.keys()) == {"first_half", "second_half"}
    assert list(result["first_half"].index) == ["A"]
    assert list(result["second_half"].index) == ["A"]
