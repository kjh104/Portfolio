"""위험 지표: 변동성, Sharpe 비율, 최대낙폭(MDD).

이 프로젝트의 핵심 분석 지표 — 크립토 편입이 위험 대비 수익률을 개선하는지 판단하는 근거.
"""

import numpy as np
import pandas as pd


def volatility(returns: pd.Series, periods_per_year: int = 252) -> float:
    """일별 수익률의 연환산 변동성(표준편차)을 계산한다."""
    return returns.std() * np.sqrt(periods_per_year)


def sharpe_ratio(
    returns: pd.Series, risk_free_rate: float = 0.0, periods_per_year: int = 252
) -> float:
    """연환산 Sharpe 비율 = 연환산 초과수익률 / 연환산 변동성."""
    daily_rf = risk_free_rate / periods_per_year
    excess_returns = returns - daily_rf
    ann_excess_return = excess_returns.mean() * periods_per_year
    ann_vol = volatility(returns, periods_per_year)
    if ann_vol < 1e-12:  # 부동소수점 오차로 완전한 0이 되지 않는 경우까지 방어
        return 0.0
    return ann_excess_return / ann_vol


def max_drawdown(returns: pd.Series) -> float:
    """일별 수익률로부터 최대낙폭(MDD, 고점 대비 최대 하락폭, 음수)을 계산한다."""
    wealth_index = (1 + returns).cumprod()
    running_max = wealth_index.cummax()
    drawdown = wealth_index / running_max - 1
    return drawdown.min()
