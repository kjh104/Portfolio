"""가중치 시나리오별 포트폴리오를 구성한다 (예: S&P500 97% + BTC/ETH 3%)."""

import pandas as pd

# 크립토 편입 비중을 0% -> 30%까지 늘려가며 비교하는 5개 포트폴리오 시나리오.
PORTFOLIOS = {
    "A": {"SPY": 1.00, "BTC": 0.00, "ETH": 0.00},
    "B": {"SPY": 0.95, "BTC": 0.05, "ETH": 0.00},
    "C": {"SPY": 0.90, "BTC": 0.10, "ETH": 0.00},
    "D": {"SPY": 0.80, "BTC": 0.20, "ETH": 0.00},
    "E": {"SPY": 0.70, "BTC": 0.20, "ETH": 0.10},
}


def portfolio_returns(returns_df: pd.DataFrame, weights: dict) -> pd.Series:
    """자산별 일별 수익률(returns_df, 컬럼=자산)에 가중치를 적용해 포트폴리오 일별 수익률을 계산한다.

    매일 가중치를 그대로 유지하도록 재조정(rebalance)한다고 가정한 단순 가중합 방식이다.
    """
    total_weight = sum(weights.values())
    if abs(total_weight - 1.0) > 1e-6:
        raise ValueError(f"가중치 합이 1이 아닙니다: {total_weight}")
    return sum(returns_df[asset] * weight for asset, weight in weights.items())
