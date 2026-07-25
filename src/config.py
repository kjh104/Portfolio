"""프로젝트 공통 설정값 (티커, 분석 기간, 무위험이자율, 크립토 편입 비중 시나리오)."""

# 분석 대상 티커
SP500_TICKER = "^GSPC"
BTC_TICKER = "BTC-USD"
ETH_TICKER = "ETH-USD"

# 분석 기간
START_DATE = "2018-01-01"
END_DATE = "2025-12-31"

# Sharpe/Sortino 계산용 무위험이자율 (연율)
RISK_FREE_RATE = 0.0

# 백테스트할 크립토 편입 비중 시나리오 (BTC+ETH 합산 비중)
CRYPTO_WEIGHT_SCENARIOS = [0.0, 0.01, 0.03, 0.05, 0.10]

# BTC:ETH 내부 비중 (크립토 배분 중에서)
BTC_ETH_SPLIT = {"BTC": 0.7, "ETH": 0.3}
