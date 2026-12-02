from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


PROJECT_ROOT = (Path(__file__).resolve().parent / "../../03_python(파이썬)/day18(18일차)/roastery-location-analysis").resolve()
DATA_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_DIR = PROJECT_ROOT / "artifacts" / "portfolio"
FIGURE_DIR = OUTPUT_DIR / "figures"
FIGURE_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.dpi"] = 150

BLUE = "#3C87C8"
ORANGE = "#F2A65A"
GRAY = "#AAB2BD"
GRID = "#AAB2BD"


def save_figure(fig, filename: str) -> None:
    fig.savefig(FIGURE_DIR / filename, bbox_inches="tight")
    plt.close(fig)


def make_analysis_top5_scores() -> None:
    top5 = pd.read_csv(
        DATA_DIR / "09_top5_foreigner_adjusted.csv",
        encoding="utf-8-sig",
    ).sort_values("외국인지표_반영_추천순위")

    names = top5["상권_코드_명"].replace(
        {"문래역(문래로데오거리)": "문래역"}
    )
    sales_contribution = top5["매출점수_0_100"] * 0.8
    foreigner_contribution = top5["외국인유입지수_0_100"] * 0.2
    totals = top5["종합점수_0_100"]
    y = np.arange(len(top5))

    fig, ax = plt.subplots(figsize=(10, 6), constrained_layout=True)
    fig.suptitle(
        "분석 결과 2: 최종 후보 5곳의 종합점수 구성",
        fontsize=18,
        fontweight="bold",
    )
    ax.barh(
        y,
        sales_contribution,
        color=BLUE,
        label="매출점수 기여분(80%)",
    )
    ax.barh(
        y,
        foreigner_contribution,
        left=sales_contribution,
        color=ORANGE,
        label="외국인 지수 기여분(20%)",
    )

    for row, total in zip(y, totals):
        total_label = Decimal(str(total)).quantize(
            Decimal("0.01"),
            rounding=ROUND_HALF_UP,
        )
        ax.text(
            total + 1.0,
            row,
            f"{total_label}",
            va="center",
            fontsize=11,
            fontweight="bold",
        )

    ax.set_yticks(y, names)
    ax.invert_yaxis()
    ax.set_xlim(0, 100)
    ax.set_xlabel("종합점수(점)")
    ax.grid(axis="x", alpha=0.25, color=GRID)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, -0.12),
        ncol=2,
        frameon=False,
    )

    save_figure(fig, "kwon-analysis-top5-scores.png")


def make_weight_sensitivity() -> None:
    scored = pd.read_csv(
        DATA_DIR / "08_candidate_trade_areas_foreigner_scored.csv",
        encoding="utf-8-sig",
    )
    weights = [
        ("100:0", 1.0),
        ("90:10", 0.9),
        ("80:20", 0.8),
        ("70:30", 0.7),
        ("60:40", 0.6),
        ("50:50", 0.5),
    ]

    result_rows = []
    top5_by_weight = {}
    for label, sales_weight in weights:
        ranked = scored.copy()
        ranked["민감도_종합점수"] = (
            ranked["매출점수_0_100"] * sales_weight
            + ranked["외국인유입지수_0_100"] * (1 - sales_weight)
        )
        ranked = ranked.sort_values(
            [
                "민감도_종합점수",
                "매출점수_0_100",
                "외국인유입지수_0_100",
            ],
            ascending=[False, False, False],
            kind="mergesort",
        ).reset_index(drop=True)
        ranked["민감도_순위"] = np.arange(1, len(ranked) + 1)
        top5 = ranked.head(5).copy()
        top5_by_weight[label] = top5.set_index("상권_코드_명")[
            "민감도_순위"
        ].to_dict()

        for _, row in top5.iterrows():
            result_rows.append(
                {
                    "가중치": label,
                    "매출가중치": round(sales_weight, 2),
                    "외국인가중치": round(1 - sales_weight, 2),
                    "순위": int(row["민감도_순위"]),
                    "상권_코드": row["상권_코드"],
                    "상권_코드_명": row["상권_코드_명"],
                    "민감도_종합점수": round(
                        row["민감도_종합점수"],
                        6,
                    ),
                }
            )

    sensitivity = pd.DataFrame(result_rows)
    baseline = set(
        sensitivity.loc[
            sensitivity["가중치"].eq("80:20"),
            "상권_코드_명",
        ]
    )
    overlap = (
        sensitivity.groupby("가중치")["상권_코드_명"]
        .apply(lambda names: len(set(names) & baseline))
        .to_dict()
    )
    sensitivity["80대20_상위5_공통개수"] = sensitivity["가중치"].map(overlap)
    sensitivity.to_csv(
        OUTPUT_DIR / "kwon-weight-sensitivity-top5.csv",
        index=False,
        encoding="utf-8-sig",
    )

    baseline_order = list(
        sensitivity.loc[
            sensitivity["가중치"].eq("80:20"),
        ].sort_values("순위")["상권_코드_명"]
    )
    union = set(sensitivity["상권_코드_명"])
    other_candidates = sorted(union - set(baseline_order))
    candidates = baseline_order + other_candidates

    rank_matrix = np.full((len(candidates), len(weights)), np.nan)
    for col, (label, _) in enumerate(weights):
        for row, candidate in enumerate(candidates):
            rank = top5_by_weight[label].get(candidate)
            if rank is not None:
                rank_matrix[row, col] = rank

    display_matrix = 6 - rank_matrix
    cmap = plt.cm.Blues.copy()
    cmap.set_bad("#F2F3F5")

    fig_height = max(5.2, 0.55 * len(candidates) + 2.2)
    fig, ax = plt.subplots(
        figsize=(10, fig_height),
        constrained_layout=True,
    )
    fig.suptitle(
        "가중치 민감도 분석: 최종 5곳의 순위 변화",
        fontsize=18,
        fontweight="bold",
    )
    ax.imshow(
        np.ma.masked_invalid(display_matrix),
        cmap=cmap,
        vmin=1,
        vmax=5,
        aspect="auto",
    )
    ax.set_xticks(
        np.arange(len(weights)),
        [label for label, _ in weights],
    )
    ax.set_yticks(np.arange(len(candidates)), candidates)
    ax.set_xlabel("매출점수 : 외국인 유입지수")
    ax.set_title("셀의 숫자는 해당 가중치에서의 순위", fontsize=12)

    for row in range(len(candidates)):
        for col in range(len(weights)):
            rank = rank_matrix[row, col]
            if np.isnan(rank):
                label = "–"
                color = "#6B7280"
            else:
                label = str(int(rank))
                color = "white" if rank <= 2 else "#1F2937"
            ax.text(
                col,
                row,
                label,
                ha="center",
                va="center",
                fontsize=11,
                fontweight="bold" if not np.isnan(rank) else "normal",
                color=color,
            )

    ax.set_xticks(
        np.arange(-0.5, len(weights), 1),
        minor=True,
    )
    ax.set_yticks(
        np.arange(-0.5, len(candidates), 1),
        minor=True,
    )
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="minor", bottom=False, left=False)
    ax.spines[:].set_visible(False)

    save_figure(fig, "kwon-weight-sensitivity.png")


def add_jittered_points(ax, values, x, color, seed) -> None:
    rng = np.random.default_rng(seed)
    jitter = rng.normal(0, 0.045, len(values))
    ax.scatter(
        np.full(len(values), x) + jitter,
        values,
        s=34,
        alpha=0.58,
        color=color,
        edgecolors="none",
    )


def draw_group_boxplot(
    values_pass,
    values_fail,
    ylabel,
    title,
    note,
    filename,
    note_x=0.04,
) -> None:
    fig, ax = plt.subplots(figsize=(8.5, 6), constrained_layout=True)
    fig.suptitle(title, fontsize=18, fontweight="bold")
    box = ax.boxplot(
        [values_pass, values_fail],
        patch_artist=True,
        widths=0.5,
        showfliers=False,
        medianprops={"color": "#222222", "linewidth": 2.2},
    )
    for patch, color in zip(box["boxes"], [BLUE, GRAY]):
        patch.set_facecolor(color)
        patch.set_alpha(0.45)

    add_jittered_points(ax, np.asarray(values_pass), 1, BLUE, 10)
    add_jittered_points(ax, np.asarray(values_fail), 2, GRAY, 20)
    ax.set_xticks([1, 2], ["평일 매출 우세\n33개", "주말 동등·우세\n19개"])
    ax.set_ylabel(ylabel)
    ax.text(
        note_x,
        0.96,
        note,
        transform=ax.transAxes,
        va="top",
        fontsize=11,
    )
    ax.grid(axis="y", alpha=0.25, color=GRID)
    ax.spines[["top", "right"]].set_visible(False)

    save_figure(fig, filename)


def make_hypothesis_results() -> None:
    office = pd.read_csv(
        DATA_DIR / "02_office_trade_area_filter.csv",
        encoding="utf-8-sig",
    )
    scored = pd.read_csv(
        DATA_DIR / "08_candidate_trade_areas_foreigner_scored.csv",
        encoding="utf-8-sig",
    )

    measurable = office["평일_주말_매출강도"].notna()
    passed = office["오피스형_필터통과"].eq(True)

    q1_pass = office.loc[
        measurable & passed,
        "직장인구_밀도_명_ha",
    ].dropna()
    q1_fail = office.loc[
        measurable & ~passed,
        "직장인구_밀도_명_ha",
    ].dropna()
    q2_pass = (
        office.loc[
            measurable & passed,
            "11_14시_매출비중",
        ].dropna()
        * 100
    )
    q2_fail = (
        office.loc[
            measurable & ~passed,
            "11_14시_매출비중",
        ].dropna()
        * 100
    )

    draw_group_boxplot(
        q1_pass,
        q1_fail,
        "직장인구 밀도(명/ha)",
        "가설 검증 Q1: 평일 매출 우세 상권의 직장인구 밀도",
        "중앙값 282.92 vs 132.54명/ha\nU = 427.0 · Cliff's delta = 0.362\nHolm 보정 p = 0.032",
        "kwon-hypothesis-q1-workplace-density.png",
        note_x=0.58,
    )

    draw_group_boxplot(
        q2_pass,
        q2_fail,
        "11~14시 매출 비중(%)",
        "가설 검증 Q2: 평일 매출 우세 상권의 점심 매출 비중",
        "중앙값 43.63% vs 32.03%\nU = 491.0 · Cliff's delta = 0.566\nHolm 보정 p = 0.001",
        "kwon-hypothesis-q2-lunch-share.png",
    )

    x = scored["외국인유입지수_0_100"].to_numpy()
    y = scored["점포당_월평균_추정매출_원"].to_numpy() / 1_000_000
    trend = np.polyfit(x, y, 1)
    x_line = np.linspace(x.min(), x.max(), 100)

    fig, ax = plt.subplots(figsize=(8.5, 6), constrained_layout=True)
    fig.suptitle(
        "가설 검증 Q3: 외국인 유입지수와 점포당 추정매출",
        fontsize=18,
        fontweight="bold",
    )
    ax.scatter(
        x,
        y,
        s=50,
        alpha=0.75,
        color=BLUE,
        edgecolor="white",
        linewidth=0.6,
    )
    ax.plot(
        x_line,
        np.polyval(trend, x_line),
        color=ORANGE,
        linewidth=2.2,
    )
    ax.set_xlabel("외국인 유입지수(점)")
    ax.set_ylabel("점포당 월평균 추정매출(백만원)")
    ax.text(
        0.04,
        0.96,
        "n = 33 · Spearman rho = 0.321\nHolm 보정 p = 0.034\n95% 단측 부트스트랩 하한 = 0.043",
        transform=ax.transAxes,
        va="top",
        fontsize=11,
    )
    ax.grid(alpha=0.25, color=GRID)
    ax.spines[["top", "right"]].set_visible(False)

    save_figure(fig, "kwon-hypothesis-q3-foreigner-sales.png")


if __name__ == "__main__":
    make_analysis_top5_scores()
    make_weight_sensitivity()
    make_hypothesis_results()
