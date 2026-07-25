"""평균-분산 최적화 및 효율적 투자선(efficient frontier) 계산.

크립토 편입 포트폴리오가 효율적 투자선 상 어디에 위치하는지 확인하는 용도.

TODO:
- efficient_frontier(returns_df, n_portfolios=5000) -> pd.DataFrame (무작위/최적화 포트폴리오들의 위험-수익 좌표)
- max_sharpe_portfolio(returns_df, risk_free_rate) -> dict (최적 가중치)
"""
