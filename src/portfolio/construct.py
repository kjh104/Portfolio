"""가중치 시나리오별 포트폴리오를 구성한다 (예: S&P500 97% + BTC/ETH 3%)."""

import pandas as pd

# 크립토 편입 비중을 0% -> 30%까지 늘려가며 비교하는 5개 포트폴리오 시나리오.
#
# 구간을 이렇게 나눈 이유:
# - A(0%)는 비교 기준이 되는 순수 SPY 포트폴리오.
# - B/C(5%, 10%)는 실제 기관 투자자가 정책적으로 검토하는 현실적인 소액 편입 구간.
#   이 두 단계만으로도 "소량 편입 시 위험 대비 수익률이 개선되는지"를 확인할 수 있다.
# - D(20%)는 BTC 단독 편입의 상한선 격 시나리오로, Sharpe가 어디서 꺾이는지(최적점)를 보기 위해 포함.
# - E(20% BTC + 10% ETH)는 D와 총 크립토 비중(30%)이 비슷하지만 ETH를 추가로 섞어서,
#   "크립토를 다양화하면 분산 효과가 커지는가, 아니면 리스크만 늘어나는가"를 D와 직접 비교하기 위한 시나리오.
#   (BTC-ETH 상관관계가 0.80으로 매우 높다는 앞선 분석 결과와 대조해서 해석한다.)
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
