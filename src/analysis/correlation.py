"""S&P500·BTC·ETH 간 상관관계 분석 — 분산투자 효과의 근거를 제공한다."""

import pandas as pd


def correlation_matrix(returns_df: pd.DataFrame) -> pd.DataFrame:
    """자산별 일별 수익률 데이터프레임(컬럼=자산)으로부터 상관계수 행렬을 계산한다."""
    return returns_df.corr()
