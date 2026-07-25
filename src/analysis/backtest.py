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
