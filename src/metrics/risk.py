"""위험 지표: 변동성, Sharpe/Sortino 비율, 최대낙폭(MDD), VaR/CVaR.

이 프로젝트의 핵심 분석 지표 — 크립토 편입이 위험 대비 수익률을 개선하는지 판단하는 근거.

TODO:
- volatility(returns, periods_per_year=252) -> float
- sharpe_ratio(returns, risk_free_rate) -> float
- sortino_ratio(returns, risk_free_rate) -> float
- max_drawdown(cumulative_returns) -> float
- value_at_risk(returns, confidence=0.95) -> float
- conditional_value_at_risk(returns, confidence=0.95) -> float
"""
