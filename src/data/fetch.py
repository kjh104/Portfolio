"""yfinance로 SPY·BTC·ETH 일별 가격 데이터를 수집해 data/raw/에 CSV로 저장한다.

실행: 프로젝트 루트에서 `python -m src.data.fetch`
"""

from pathlib import Path

import pandas as pd
import yfinance as yf

from src.config import BTC_TICKER, ETH_TICKER, SP500_TICKER

RAW_DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "raw"

TICKERS = {
    "SPY": SP500_TICKER,
    "BTC": BTC_TICKER,
    "ETH": ETH_TICKER,
}


def fetch_price_history(ticker: str) -> pd.DataFrame:
    """해당 티커의 야후 파이낸스 상 최대 가능 기간 일별 가격 데이터를 받아온다."""
    df = yf.download(ticker, period="max", interval="1d", auto_adjust=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    return df


def save_raw_csv(name: str, df: pd.DataFrame) -> Path:
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = RAW_DATA_DIR / f"{name}.csv"
    df.to_csv(path)
    return path


def main() -> None:
    for name, ticker in TICKERS.items():
        print(f"[{name}] {ticker} 다운로드 중...")
        df = fetch_price_history(ticker)
        path = save_raw_csv(name, df)
        print(f"[{name}] {len(df)}행 저장 완료 -> {path} "
              f"(기간: {df.index.min().date()} ~ {df.index.max().date()})")


if __name__ == "__main__":
    main()
