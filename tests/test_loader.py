"""data/loader.py 검증. data/raw/의 실제 다운로드 데이터가 있어야 통과한다."""

import pandas as pd

from src.data.loader import load_aligned_returns


def test_load_aligned_returns_has_no_missing_values():
    returns_df = load_aligned_returns()
    assert not returns_df.isna().any().any()


def test_load_aligned_returns_columns_match_requested_assets():
    returns_df = load_aligned_returns(["SPY", "BTC"])
    assert list(returns_df.columns) == ["SPY", "BTC"]


def test_load_aligned_returns_all_columns_same_length():
    returns_df = load_aligned_returns()
    assert returns_df["SPY"].notna().sum() == len(returns_df)
    assert isinstance(returns_df.index, pd.DatetimeIndex)
