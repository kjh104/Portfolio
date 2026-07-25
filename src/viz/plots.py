"""분석 결과 시각화 함수 모음.

TODO:
- plot_cumulative_returns(returns_df, scenarios)
- plot_risk_return_scatter(backtest_results)
- plot_drawdown(cumulative_returns)
- plot_efficient_frontier(frontier_df)
"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

# 진단(diverging) 컬러맵: 음의 상관(빨강) - 무상관(회색) - 양의 상관(파랑)
_DIVERGING_CMAP = LinearSegmentedColormap.from_list(
    "diverging_corr", ["#e34948", "#f0efec", "#2a78d6"]
)


def plot_correlation_heatmap(corr: pd.DataFrame, out_path: Path) -> None:
    """상관계수 행렬을 진단 컬러맵 히트맵(각 셀에 값 라벨 포함)으로 저장한다."""
    labels = corr.columns.tolist()

    fig, ax = plt.subplots(figsize=(5, 4.5), facecolor="#fcfcfb")
    im = ax.imshow(corr.values, cmap=_DIVERGING_CMAP, vmin=-1, vmax=1)

    ax.set_xticks(range(len(labels)))
    ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(labels, fontsize=10)
    ax.set_yticklabels(labels, fontsize=10)
    ax.spines[:].set_visible(False)

    for i in range(len(labels)):
        for j in range(len(labels)):
            value = corr.values[i, j]
            text_color = "#ffffff" if abs(value) > 0.6 else "#0b0b0b"
            ax.text(
                j, i, f"{value:.2f}",
                ha="center", va="center",
                color=text_color, fontsize=12, fontweight="bold",
            )

    ax.set_title("Correlation Matrix — Daily Returns (SPY / BTC / ETH)", fontsize=11, loc="left", color="#0b0b0b")
    cbar = fig.colorbar(im, ax=ax, shrink=0.8)
    cbar.set_label("Correlation", fontsize=9, color="#52514e")
    cbar.ax.tick_params(labelsize=8, colors="#898781")

    fig.tight_layout()
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
