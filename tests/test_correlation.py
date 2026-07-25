"""analysis/correlation.py 계산 검증."""

import pandas as pd
import pytest

from src.analysis.correlation import correlation_matrix


def test_correlation_matrix_known_relationships():
    a = pd.Series([0.01, 0.02, -0.01, 0.03, 0.00])
    df = pd.DataFrame({
        "A": a,
        "B": a * 2,   # A와 완전 양의 상관
        "C": -a,      # A와 완전 음의 상관
    })
    corr = correlation_matrix(df)

    assert corr.loc["A", "A"] == pytest.approx(1.0)
    assert corr.loc["A", "B"] == pytest.approx(1.0)
    assert corr.loc["A", "C"] == pytest.approx(-1.0)
    assert corr.loc["B", "C"] == pytest.approx(-1.0)
