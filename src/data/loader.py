"""data/raw/ 원본 가격 데이터를 정제해 자산 간 공통 거래일로 정렬한 일별 수익률로 만든다."""

from pathlib import Path

import pandas as pd

from src.metrics.returns import daily_returns

RAW_DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "raw"
PROCESSED_DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "processed"

ASSET_FILES = {"SPY": "SPY.csv", "BTC": "BTC.csv", "ETH": "ETH.csv"}


def load_price(name: str) -> pd.Series:
    """data/raw/{name}.csv에서 수정종가(Adj Close) 시계열을 불러온다."""
    path = RAW_DATA_DIR / ASSET_FILES[name]
    return pd.read_csv(path, index_col=0, parse_dates=True)["Adj Close"]


def load_aligned_returns(assets: list[str] | None = None) -> pd.DataFrame:
    """자산별 일별 수익률을 공통 거래일(inner join)로 정렬한 데이터프레임을 반환한다.

    BTC/ETH는 주말에도 거래되지만 SPY는 평일에만 거래되므로, inner join을 적용하면
    자연스럽게 SPY의 거래일(연 약 252일) 기준으로 세 자산이 정렬된다.
    """
    assets = assets or list(ASSET_FILES)
    returns = {name: daily_returns(load_price(name)) for name in assets}
    returns_df = pd.concat(returns, axis=1, join="inner")
    returns_df.columns = assets
    return returns_df


def save_processed_returns(returns_df: pd.DataFrame, filename: str = "aligned_returns.csv") -> Path:
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
    path = PROCESSED_DATA_DIR / filename
    returns_df.to_csv(path)
    return path
