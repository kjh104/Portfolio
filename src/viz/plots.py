"""분석 결과 시각화 함수 모음."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap

# 진단(diverging) 컬러맵: 음의 상관(빨강) - 무상관(회색) - 양의 상관(파랑)
_DIVERGING_CMAP = LinearSegmentedColormap.from_list(
    "diverging_corr", ["#e34948", "#f0efec", "#2a78d6"]
)

# 카테고리 컬러: 포트폴리오마다 고정된 순서로 색을 배정한다 (A=blue, B=aqua, ...).
_CATEGORICAL_COLORS = ["#2a78d6", "#1baf7a", "#eda100", "#008300", "#4a3aa7", "#e34948"]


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


def plot_cumulative_returns(portfolio_cum_returns: dict, out_path: Path) -> None:
    """포트폴리오별 누적수익률 곡선을 하나의 그래프에 겹쳐 그린다.

    portfolio_cum_returns: {포트폴리오 이름: 누적수익률 pd.Series} 형태의 딕셔너리.
    """
    fig, ax = plt.subplots(figsize=(9, 5), facecolor="#fcfcfb")
    ax.set_facecolor("#fcfcfb")

    for (name, series), color in zip(portfolio_cum_returns.items(), _CATEGORICAL_COLORS):
        ax.plot(series.index, series.values * 100, linewidth=2, color=color, label=name)

    # 라벨이 서로 겹치지 않도록, 끝값 기준으로 정렬해서 최소 간격을 강제로 벌려준다.
    finals = sorted(
        ((name, series.iloc[-1] * 100) for name, series in portfolio_cum_returns.items()),
        key=lambda x: x[1],
    )
    y_span = ax.get_ylim()[1] - ax.get_ylim()[0]
    min_gap = y_span * 0.045
    placed_y = []
    for _, value in finals:
        y = value if not placed_y or value - placed_y[-1] >= min_gap else placed_y[-1] + min_gap
        placed_y.append(y)
    last_x = next(iter(portfolio_cum_returns.values())).index[-1]
    colors_by_name = dict(zip(portfolio_cum_returns.keys(), _CATEGORICAL_COLORS))
    for (name, value), y in zip(finals, placed_y):
        ax.annotate(
            f" {name}  {value:+.0f}%",
            xy=(last_x, y),
            xytext=(4, 0),
            textcoords="offset points",
            va="center",
            fontsize=9,
            color=colors_by_name[name],
            fontweight="bold",
        )

    ax.set_title("Cumulative Return by Portfolio (2017-11-10 ~ today)", fontsize=12, loc="left", color="#0b0b0b")
    ax.set_ylabel("Cumulative return (%)", fontsize=10, color="#52514e")
    ax.grid(True, linewidth=0.5, color="#e1e0d9")
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#c3c2b7")
    ax.tick_params(colors="#898781", labelsize=9)
    ax.legend(loc="upper left", frameon=False, fontsize=9)

    fig.tight_layout()
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def plot_sharpe_by_period(backtest_by_period: dict, out_path: Path) -> None:
    """포트폴리오별 Sharpe 비율을 구간(전체/전반부/후반부)별로 나란히 비교하는 막대그래프.

    backtest_by_period: {"Full period": df, "First half": df, "Second half": df} 형태.
    각 df는 run_backtest()의 반환값(인덱스=포트폴리오, "Sharpe" 컬럼 포함)이어야 한다.
    이 프로젝트의 핵심 발견(구간에 따라 순위가 뒤집힘)을 한 그림으로 보여준다.
    """
    period_colors = dict(zip(backtest_by_period.keys(), _CATEGORICAL_COLORS))
    portfolios = list(next(iter(backtest_by_period.values())).index)

    n_periods = len(backtest_by_period)
    bar_width = 0.8 / n_periods
    x = range(len(portfolios))

    fig, ax = plt.subplots(figsize=(9, 5), facecolor="#fcfcfb")
    ax.set_facecolor("#fcfcfb")

    for i, (period_name, df) in enumerate(backtest_by_period.items()):
        offsets = [xi + (i - (n_periods - 1) / 2) * bar_width for xi in x]
        values = df.loc[portfolios, "Sharpe"].values
        bars = ax.bar(offsets, values, width=bar_width * 0.92, color=period_colors[period_name], label=period_name)
        for rect, value in zip(bars, values):
            ax.annotate(
                f"{value:.2f}",
                xy=(rect.get_x() + rect.get_width() / 2, value),
                xytext=(0, 2 if value >= 0 else -10),
                textcoords="offset points",
                ha="center",
                fontsize=7.5,
                color="#52514e",
            )

    ax.axhline(0, color="#c3c2b7", linewidth=1)
    ax.set_xticks(list(x))
    ax.set_xticklabels(portfolios)
    ax.set_title("Sharpe Ratio by Portfolio — Full Period vs. Sub-Periods", fontsize=12, loc="left", color="#0b0b0b")
    ax.set_ylabel("Sharpe ratio", fontsize=10, color="#52514e")
    ax.grid(True, axis="y", linewidth=0.5, color="#e1e0d9")
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#c3c2b7")
    ax.tick_params(colors="#898781", labelsize=9)
    ax.legend(loc="upper left", frameon=False, fontsize=9, ncol=3)

    fig.tight_layout()
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)


def plot_risk_return_scatter(backtest_results: pd.DataFrame, out_path: Path) -> None:
    """포트폴리오별 변동성(x) 대비 CAGR(y) 산점도. Sharpe가 가장 높은 지점을 한눈에 보여준다."""
    fig, ax = plt.subplots(figsize=(7, 5.5), facecolor="#fcfcfb")
    ax.set_facecolor("#fcfcfb")

    for (name, row), color in zip(backtest_results.iterrows(), _CATEGORICAL_COLORS):
        ax.scatter(row["Volatility"] * 100, row["CAGR"] * 100, s=90, color=color, zorder=3)
        ax.annotate(
            f"{name} (Sharpe {row['Sharpe']:.2f})",
            xy=(row["Volatility"] * 100, row["CAGR"] * 100),
            xytext=(6, 6),
            textcoords="offset points",
            fontsize=9,
            color=color,
            fontweight="bold",
        )

    ax.set_title("Risk vs. Return by Portfolio", fontsize=12, loc="left", color="#0b0b0b")
    ax.set_xlabel("Annualized volatility (%)", fontsize=10, color="#52514e")
    ax.set_ylabel("CAGR (%)", fontsize=10, color="#52514e")
    ax.grid(True, linewidth=0.5, color="#e1e0d9")
    ax.spines[["top", "right"]].set_visible(False)
    ax.spines[["left", "bottom"]].set_color("#c3c2b7")
    ax.tick_params(colors="#898781", labelsize=9)

    fig.tight_layout()
    Path(out_path).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
