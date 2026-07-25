"""portfolio.construct.PORTFOLIOS의 각 시나리오를 백테스트하고 결과를 표로 비교한다."""

import pandas as pd

from src.metrics.returns import cagr
from src.metrics.risk import max_drawdown, sharpe_ratio, volatility
from src.portfolio.construct import portfolio_returns


def run_backtest(
    returns_df: pd.DataFrame,
    portfolios: dict,
    periods_per_year: int = 252,
    risk_free_rate: float = 0.0,
) -> pd.DataFrame:
    """포트폴리오별 CAGR, 변동성, Sharpe, MDD를 계산해 하나의 표로 정리한다."""
    rows = []
    for name, weights in portfolios.items():
        port_returns = portfolio_returns(returns_df, weights)
        rows.append(
            {
                "Portfolio": name,
                "CAGR": cagr(port_returns, periods_per_year),
                "Volatility": volatility(port_returns, periods_per_year),
                "Sharpe": sharpe_ratio(port_returns, risk_free_rate, periods_per_year),
                "Max Drawdown": max_drawdown(port_returns),
            }
        )
    return pd.DataFrame(rows).set_index("Portfolio")


def run_backtest_by_period(
    returns_df: pd.DataFrame,
    portfolios: dict,
    periods_per_year: int = 252,
    risk_free_rate: float = 0.0,
) -> dict[str, pd.DataFrame]:
    """전체 기간을 전반부/후반부로 나눠 각각 백테스트한다.

    단일 기간 전체로만 백테스트하면 "그 기간에만 우연히 나온 결과"일 위험이 있다.
    기간을 나눠도 같은 결론(예: 특정 포트폴리오의 Sharpe 우위)이 유지되는지 확인해
    분석의 강건성(robustness)을 검증하기 위한 함수다.
    """
    midpoint = len(returns_df) // 2
    first_half = returns_df.iloc[:midpoint]
    second_half = returns_df.iloc[midpoint:]
    return {
        "first_half": run_backtest(first_half, portfolios, periods_per_year, risk_free_rate),
        "second_half": run_backtest(second_half, portfolios, periods_per_year, risk_free_rate),
    }
