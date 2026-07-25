# S&P 500 + BTC/ETH Portfolio Risk-Return Analysis

기관 투자자가 S&P 500 포트폴리오에 BTC와 ETH를 일부 편입했을 때,
위험 대비 수익률(risk-adjusted return)이 어떻게 달라지는지 분석하는 프로젝트입니다.

## 분석 질문

- BTC/ETH를 0%, 1%, 3%, 5%, 10% 비중으로 편입하면 포트폴리오의 변동성·Sharpe ratio·최대낙폭(MDD)은 어떻게 변하는가?
- S&P 500과 BTC/ETH의 상관관계는 분산투자 효과를 만들어내는가?
- 크립토 편입 포트폴리오는 평균-분산 효율적 투자선(efficient frontier) 상 어디에 위치하는가?

## 프로젝트 구조

```
src/
├── config.py         # 티커, 분석 기간, 무위험이자율 등 공통 설정
├── data/              # 가격 데이터 수집·로드
├── portfolio/         # 가중치 시나리오별 포트폴리오 구성
├── metrics/           # 수익률·위험 지표 계산
├── analysis/          # 상관관계·최적화·백테스트
└── viz/               # 시각화

notebooks/             # 분석 실행 및 결과 리포트
tests/                 # 단위 테스트
outputs/               # 생성된 차트·리포트
```

## 실행 방법

(작성 예정)

## 데이터 출처

`yfinance`를 통한 S&P 500 (`^GSPC`), BTC-USD, ETH-USD 일별 가격 데이터
