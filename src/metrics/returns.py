"""수익률 지표: 일별 수익률, 누적수익률, 연환산수익률(CAGR)."""

import pandas as pd


def daily_returns(prices: pd.Series) -> pd.Series:
    """가격 시계열로부터 일별 수익률(전일 대비 변화율)을 계산한다."""
    return prices.pct_change().dropna()


def cumulative_return(returns: pd.Series) -> pd.Series:
    """일별 수익률 시계열로부터 누적수익률 시계열을 계산한다."""
    return (1 + returns).cumprod() - 1


def cagr(returns: pd.Series, periods_per_year: int = 252) -> float:
    """일별 수익률 시계열로부터 연환산수익률(CAGR)을 계산한다.

    periods_per_year는 자산의 연간 거래일수다 (주식/ETF는 252, 크립토는 365).
    """
    n_periods = len(returns)
    if n_periods == 0:
        return 0.0
    total_growth = (1 + returns).prod()
    years = n_periods / periods_per_year
    return total_growth ** (1 / years) - 1
