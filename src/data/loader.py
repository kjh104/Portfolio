"""data/raw/ 원본 데이터를 정제해 공통 기간·빈도로 정렬하고 data/processed/에 캐싱한다.

TODO:
- 세 자산(SP500·BTC·ETH)의 거래일 불일치 처리 (크립토는 주말도 거래됨)
- 결측치 처리, 일별 수익률(pct_change) 계산
- data/processed/returns.csv 로 저장
"""
