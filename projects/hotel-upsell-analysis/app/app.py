"""일본 호텔 업셀 분석 — Streamlit 스토리라인 (분석가용 상세).

실행: 이 파일이 있는 app 폴더에서 `streamlit run app.py`
데이터: app/data/*.csv (scripts/05_export_app_data.py가 만든 집계표만 사용, 예약 단위 데이터 없음)
"""
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

DATA = Path(__file__).parent / "data"
SLOT1 = "#2a78d6"   # 식사 포함 / 주 계열
SLOT2 = "#eb6834"   # 상위 등급
MUTED = "#898781"   # 맥락·기준선
OFFER_COLOR = alt.Scale(domain=["식사 포함", "상위 등급"], range=[SLOT1, SLOT2])
SOURCE = "BookingList_20260828 일본 예약(추출일 2026-08-28 가정), 공급사 호텔 목록 결합"

st.set_page_config(page_title="일본 호텔 업셀 분석", page_icon=":material/hotel:", layout="wide")


@st.cache_data
def load(name: str) -> pd.DataFrame:
    return pd.read_csv(DATA / f"{name}.csv", encoding="utf-8-sig")


def won(x: float) -> str:
    return f"{x:,.0f}원"


def signed_won(x: float) -> str:
    return f"{x:+,.0f}원"


def pct(x: float, d: int = 1) -> str:
    return f"{x * 100:.{d}f}%"


def pp(x: float, d: int = 1) -> str:
    return f"{x:+.{d}f}%p"


def interp(*lines: str) -> None:
    with st.container(border=True):
        st.markdown("**수치 해석**")
        st.markdown("\n".join(f"- {line}" for line in lines))


def footer(*lines: str) -> None:
    st.caption("  \n".join(f"* {line}" for line in lines))


def contract(rows: dict) -> None:
    with st.expander("차트 정의 (축·모집단·계산)"):
        st.markdown("\n".join(f"- **{k}**: {v}" for k, v in rows.items()))


def zero_rule() -> alt.Chart:
    return alt.Chart(pd.DataFrame({"z": [0]})).mark_rule(color=MUTED, strokeWidth=1).encode(x="z:Q")


def ci_chart(df, label, est, lo, hi, x_title, x_format, color=None, scale=OFFER_COLOR, height=None, sig_hollow=False, tooltip=None):
    """점 + 95% 신뢰구간. y는 범주(값 포함 라벨), x는 추정치."""
    height = height or max(90, 46 * len(df))
    base = alt.Chart(df).encode(y=alt.Y(f"{label}:N", sort=None, title=None, axis=alt.Axis(labelLimit=360)))
    enc_color = alt.Color(f"{color}:N", scale=scale, legend=None) if color else alt.value(SLOT1)
    rule = base.mark_rule(strokeWidth=2.5).encode(
        x=alt.X(f"{lo}:Q", title=x_title, axis=alt.Axis(format=x_format, grid=True)), x2=f"{hi}:Q", color=enc_color)
    tip = tooltip or [alt.Tooltip(f"{label}:N", title="항목"), alt.Tooltip(f"{est}:Q", title="추정치", format=x_format),
                      alt.Tooltip(f"{lo}:Q", title="95% CI 하한", format=x_format),
                      alt.Tooltip(f"{hi}:Q", title="95% CI 상한", format=x_format)]
    if sig_hollow:
        df = df.assign(_sig=((df[lo] > 0) | (df[hi] < 0)).map({True: "95% CI가 0을 포함하지 않음", False: "95% CI가 0을 포함"}))
        base = alt.Chart(df).encode(y=alt.Y(f"{label}:N", sort=None, title=None, axis=alt.Axis(labelLimit=360)))
        pts = base.mark_point(size=110, strokeWidth=2).encode(
            x=f"{est}:Q", color=enc_color,
            fill=alt.condition(alt.datum._sig == "95% CI가 0을 포함하지 않음", alt.value(SLOT1), alt.value("transparent")),
            tooltip=tip)
    else:
        pts = base.mark_point(filled=True, size=110).encode(x=f"{est}:Q", color=enc_color, tooltip=tip)
    return (zero_rule() + rule + pts).properties(height=height)


# ---------------------------------------------------------------- 데이터
kpi = load("kpi").iloc[0]
month = load("month")
cc = load("cancel_compare")
tests = load("tests")
params = load("breakeven_params").set_index("offer")
ss = load("sample_size")
sens = load("sensitivity")
het = load("heterogeneity")
flow = load("flow")
quality = load("quality")
defs = load("definitions")
stay = load("stay_metric")
ni = load("abandon_ni")
dec = load("meal_decomposition").iloc[0]
T = tests.set_index("hypothesis")

meal_k, meal_d = params.loc["식사 포함", "k_base"], params.loc["식사 포함", "delta"]
tier_k, tier_d = params.loc["상위 등급", "k_base"], params.loc["상위 등급", "delta"]
meal_dc = params.loc["식사 포함", "delta_cons"]   # 보수적 Δ: 취소가 같다고 가정한 K × 가격 프리미엄
meal_mult, tier_mult = meal_k / meal_d, tier_k / tier_d
meal_mult_c = meal_k / meal_dc

# ---------------------------------------------------------------- 사이드바
with st.sidebar:
    st.markdown("### 목차")
    st.markdown("\n".join([
        "1. [1차에서 2차 질문으로](#s1)", "2. [취소가 판매금액을 지운다](#s2)", "3. [고가 상품 취소의 정체](#s3)",
        "4. [식사 포함이 가장 많이 남긴다](#s4)", "5. [누구에게 제안할까](#s5)", "6. [본전 수락률](#s6)",
        "7. [실험 설계와 실행 계획](#s7)", "8. [한계와 다음 단계](#s8)", "9. [부록](#s9)"]))
    st.divider()
    st.caption("집계표만 사용합니다. 호텔명·예약번호·에이전트 ID·날짜 원문은 포함하지 않습니다.")
    st.caption(f"출처: {SOURCE}")

# ---------------------------------------------------------------- 표지와 탑라인
st.title("일본 호텔 업셀 분석")
st.markdown("OTA 관점에서 고가 객실·식사 포함 상품의 판매와 취소를 함께 본 분석입니다. "
            f"체크인 {kpi.period_start} ~ {kpi.period_end}, 일본 예약 {kpi.bookings:,.0f}건.")

c = st.columns(4)
c[0].metric("분석 예약", f"{kpi.bookings:,.0f}건", help=f"호텔 {kpi.hotels:,.0f}개, 도시 {kpi.cities:,.0f}개")
c[1].metric("추출 시점 취소 상태 비중", pct(kpi.cancel_share), help=f"취소 {kpi.cancelled:,.0f} ÷ 예약 {kpi.bookings:,.0f}")
c[2].metric("판매금액 유지 비율", pct(kpi.kept_ratio), help="확정 예약 판매금액 합 ÷ 전체 판매금액 합")
c[3].metric("객실박당 취소 반영 예약금액", won(kpi.kept_per_rn), help=f"Σ유지 금액 ÷ Σ객실박({kpi.room_nights:,.0f})")

with st.container(border=True):
    st.markdown("#### 결론")
    st.markdown(
        f"같은 호텔·같은 시기 조건에서 **식사 포함 상품은 1박 가격이 {pct(T.loc['H3', 'estimate'])} 높고 취소 차이가 없어**, "
        f"객실박당 취소 반영 금액이 **{signed_won(meal_d)}** 더 남습니다. 상위 등급도 같은 방향({signed_won(tier_d)})이지만 "
        "불확실합니다. 따라서 **식사 업셀을 1순위, 2박 이상 예약의 등급 업셀을 2순위**로 A/B 테스트합니다.")
    st.caption("모든 결과는 서로 다른 예약 간의 관찰 차이입니다. 업셀 제안의 효과는 실험으로만 확인할 수 있습니다.")
footer("지표: 객실박당 취소 반영 예약금액 = Σ확정 예약 판매금액 ÷ Σ(숙박일수×객실 수), 취소 예약은 0원",
       "모집단: 일본 예약 중 실패 상태·판매금액 0 이하·미래 숙박·취소 처리 중·2025-09 체크인 제외",
       f"출처: {SOURCE}")

# ---------------------------------------------------------------- 1
st.header("1차 프로젝트의 한계가 2차 질문을 만들었다", anchor="s1", divider="gray")
st.table(pd.DataFrame({
    "구분": ["데이터", "강점", "한계", "이번 역할"],
    "1차: 검색 행동 분석 (실험 사이트)": ["직접 만든 실험 사이트 행동 로그 (참여자 41명, 검색 296건)", "노출·클릭·탐색 행동 기록",
                                  "가격·객실·재고·예약이 가상값 → 매출 질문에 답할 수 없음", "업셀 실험의 측정 이벤트 설계를 재사용"],
    "2차: 고가 객실과 취소 (이번 분석)": [f"거래 형태의 예약 데이터 (예약번호·에이전트 ID·호텔명·날짜 마스킹, 일본 {kpi.bookings:,.0f}건)", "가격·객실·식사·예약 상태 결과",
                                 "노출·행동 기록이 없음 → 제안 효과를 측정할 수 없음", "업셀 후보와 실험 판정 기준 도출"],
}).set_index("구분"))
st.caption("두 데이터는 사용자 단위로 연결되지 않습니다. 호텔 단위로 73개가 겹치지만 실험 참여자의 클릭은 4건뿐이라 데이터 대신 문제의식과 방법론으로 연결했습니다.")

# ---------------------------------------------------------------- 2
MIN_MONTH = 1000  # 주 시즌(2025-10~2026-03). 그 외 달은 예약 384건 이하라 비중이 불안정
big = month[month.bookings >= MIN_MONTH]
lo_m, hi_m = big.loc[big.cancel_share.idxmin()], big.loc[big.cancel_share.idxmax()]
st.header(f"판매금액의 {pct(1 - kpi.kept_ratio, 0)}가 취소로 사라지고, 취소 비중은 체크인 월에 따라 "
          f"{pct(lo_m.cancel_share, 0)}에서 {pct(hi_m.cancel_share, 0)}까지 움직인다", anchor="s2", divider="gray")

mm = month.assign(group=month.bookings.map(lambda n: "예약 1,000건 이상" if n >= MIN_MONTH else "예약 1,000건 미만"))
bars = alt.Chart(mm).mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4, width={"band": 0.7}).encode(
    x=alt.X("checkin_month:O", title="체크인 월 (YYYY-MM)"),
    y=alt.Y("cancel_share:Q", title="추출 시점 취소 상태 비중 (%)", axis=alt.Axis(format=".0%"), scale=alt.Scale(domain=[0, 1])),
    color=alt.Color("group:N", scale=alt.Scale(domain=["예약 1,000건 이상", "예약 1,000건 미만"], range=[SLOT1, MUTED]),
                    legend=alt.Legend(title=None, orient="top")),
    tooltip=[alt.Tooltip("checkin_month:O", title="체크인 월"), alt.Tooltip("bookings:Q", title="예약 수", format=","),
             alt.Tooltip("cancel_share:Q", title="취소 상태 비중", format=".1%"),
             alt.Tooltip("kept_per_rn:Q", title="객실박당 취소 반영 금액(원)", format=",.0f")]).properties(height=300)
mix = big.melt(id_vars=["checkin_month", "bookings"], value_vars=["meal_share", "grade5_share"], var_name="series", value_name="share")
mix["series"] = mix.series.map({"meal_share": "식사 포함 비중", "grade5_share": "5성 호텔 비중"})
lines = alt.Chart(mix).mark_line(strokeWidth=2, point=alt.OverlayMarkDef(size=60, filled=True)).encode(
    x=alt.X("checkin_month:O", title="체크인 월 (예약 1,000건 이상인 주 시즌)"),
    y=alt.Y("share:Q", title="예약 중 비중 (%)", axis=alt.Axis(format=".0%"), scale=alt.Scale(domain=[0, 0.5])),
    color=alt.Color("series:N", scale=alt.Scale(domain=["식사 포함 비중", "5성 호텔 비중"], range=[SLOT1, SLOT2]),
                    legend=alt.Legend(title=None, orient="top")),
    tooltip=[alt.Tooltip("checkin_month:O", title="체크인 월"), alt.Tooltip("series:N", title="구분"),
             alt.Tooltip("share:Q", title="비중", format=".1%"), alt.Tooltip("bookings:Q", title="예약 수", format=",")]
).properties(height=300)
col = st.columns(2)
col[0].markdown("**체크인 월별 취소 상태 비중**")
col[0].altair_chart(bars, width="stretch")
col[1].markdown("**같은 달의 고가 상품 구성**")
col[1].altair_chart(lines, width="stretch")
interp(
    f"전체 판매금액 {kpi.sale_sum / 1e8:,.1f}억 원 중 확정 예약으로 남은 금액은 {kpi.kept_sum / 1e8:,.1f}억 원으로 "
    f"{pct(kpi.kept_ratio)}입니다. 취소 상태 비중은 {pct(kpi.cancel_share)}입니다.",
    f"취소 상태 비중은 {lo_m.checkin_month} {pct(lo_m.cancel_share)}에서 {hi_m.checkin_month} {pct(hi_m.cancel_share)}로 "
    f"{(hi_m.cancel_share - lo_m.cancel_share) * 100:.1f}%p 차이 납니다 (예약 1,000건 이상인 주 시즌 기준).",
    f"{hi_m.checkin_month}은 식사 포함 {pct(hi_m.meal_share)}, 5성 {pct(hi_m.grade5_share)}, 삿포로 {pct(hi_m.sapporo_share, 0)}로 "
    "고가 상품 구성도 가장 높습니다. 시즌과 상품 구성이 겹치므로 모든 비교에서 체크인 월을 통제합니다.",
    "월별 경사의 원인(리드타임 또는 데이터 추출 방식)은 예약일 정보를 믿을 수 없어 확인하지 못했습니다.")
footer("지표: 취소 상태 비중 = 취소(Cancel confirmed·Cancel charge) ÷ 예약 수, 체크인 월별 • 회색 막대: 예약 1,000건 미만인 달",
       "오른쪽: 식사 포함 비중 = 식사 컬럼이 Breakfast 또는 Breakfast, Dinner인 예약 ÷ 예약 수, 5성 비중 = 공급사 성급 5EST ÷ 예약 수",
       f"출처: {SOURCE} • 상태 기준일 미확인으로 '최종 취소율'이 아니라 '추출 시점 취소 상태 비중'")
contract({"왼쪽 X": "체크인 연-월 (2025-10 ~ 2026-08), 순서형", "왼쪽 Y": "취소 예약 ÷ 예약 수, 0~100%",
          "오른쪽 X": "예약 1,000건 이상인 체크인 월(2025-10~2026-03)", "오른쪽 Y": "해당 월 예약 중 식사 포함·5성 비중, 0~50%",
          "집계": "월별 합계의 비율 (일별 비율 평균 아님)"})
with st.expander("표 보기"):
    st.dataframe(month[["checkin_month", "bookings", "cancel_share", "meal_share", "grade5_share", "sapporo_share", "kept_per_rn"]],
                 hide_index=True, column_config={
                     "checkin_month": "체크인 월", "bookings": st.column_config.NumberColumn("예약 수", format="%d"),
                     "cancel_share": st.column_config.NumberColumn("취소 상태 비중", format="percent"),
                     "meal_share": st.column_config.NumberColumn("식사 포함", format="percent"),
                     "grade5_share": st.column_config.NumberColumn("5성", format="percent"),
                     "sapporo_share": st.column_config.NumberColumn("삿포로", format="percent"),
                     "kept_per_rn": st.column_config.NumberColumn("객실박당 취소 반영 금액(원)", format="localized")})

# ---------------------------------------------------------------- 3
raw, adj = cc.iloc[0], cc.iloc[1]
st.header(f"고가 상품의 취소가 많아 보이는 건 대부분 시즌·호텔 구성 때문이다: 같은 조건에서는 {pp(raw.estimate_pp)}가 "
          f"{pp(adj.estimate_pp)}로 줄고 유의하지 않다", anchor="s3", divider="gray")
cdf = cc.assign(label=[f"{r.comparison} · {pp(r.estimate_pp)}" for r in cc.itertuples()])
cdf["_c"] = ["통제 전", "조정"]
chart3 = ci_chart(cdf, "label", "estimate_pp", "ci_low_pp", "ci_high_pp",
                  "상위 등급 − 스탠다드 취소 상태 비중 차이 (%p, 95% CI)", ".1f",
                  color="_c", scale=alt.Scale(domain=["통제 전", "조정"], range=[MUTED, SLOT1]))
st.altair_chart(chart3, width="stretch")
h4_or = sens[(sens.hypothesis == "H4") & (sens.type == "S3 조건부 로짓")].estimate.iat[0]
interp(
    f"통제 전 상위 등급의 취소 상태 비중은 {pct(raw.upper_share)}로 스탠다드({pct(raw.std_share)})보다 {pp(raw.estimate_pp)} 높습니다.",
    f"같은 호텔·체크인 월·식사 조건 안에서 비교하면 차이가 {pp(adj.estimate_pp)}(95% CI {adj.ci_low_pp:+.1f} ~ {adj.ci_high_pp:+.1f}%p)로 "
    f"줄고 0을 포함합니다. 조건부 로짓의 오즈비도 {h4_or:.2f}입니다. 취소 증가가 있더라도 95% 신뢰 수준에서 {pp(adj.ci_high_pp)} 이하입니다.",
    "통제 전 차이의 상당 부분은 취소가 많은 시즌과 호텔에 상위 등급이 몰린 구성에서 온 것으로 보입니다. 다만 조정 추정의 신뢰구간이 "
    f"통제 전 값({pp(raw.estimate_pp)})도 포함하므로 차이가 완전히 사라졌다고 단정하지는 않습니다.",
    "따라서 취소 관리는 상품 등급이 아니라 시즌·숙박 조건(5장)을 기준으로 설계합니다.",
    f"단, 등급 비교가 가능한 범위는 호텔 {int(adj.hotels)}개, 예약 {int(adj.n):,}건입니다.")
footer("통제 전: 두 비율 차이, 정규근사 CI(호텔 군집 미반영) • 조정: 셀(호텔×체크인 월×식사) 고정효과 선형확률모형, 통제 = 숙박일수·객실 수·"
       "금토 체크인·플랜·침대인원 유형, 호텔 군집 표준오차(t)",
       "상위 등급 = 객실명 등급 슈페리어·모더레이트·컴포트 이상, 스탠다드 = 스탠다드·이코노미, 같은 셀에 둘 다 있고 셀 예약 10건 이상",
       f"출처: {SOURCE}")
contract({"X": "상위 등급 − 스탠다드 취소 상태 비중 차이(%p), 0 기준선", "Y": "비교 방식 (값 포함)",
          "점과 선": "추정치와 95% 신뢰구간", "모집단": f"B 모집단 {int(adj.n):,}건, 호텔 {int(adj.hotels)}개"})

# ---------------------------------------------------------------- 4
eff_rows = [("1박 가격 프리미엄", "H3", "식사 포함", 100), ("1박 가격 프리미엄", "H2", "상위 등급", 100),
            ("취소 상태 비중 차이", "H5", "식사 포함", 100), ("취소 상태 비중 차이", "H4", "상위 등급", 100),
            ("객실박당 취소 반영 금액 차이", "H5b", "식사 포함", 1), ("객실박당 취소 반영 금액 차이", "H7", "상위 등급", 1)]
eff = pd.DataFrame([{"metric": m, "offer": o, "est": T.loc[h, "estimate"] * s, "lo": T.loc[h, "ci_low"] * s,
                     "hi": T.loc[h, "ci_high"] * s, "n": T.loc[h, "n_bookings"], "hotels": T.loc[h, "n_hotels"], "h": h}
                    for m, h, o, s in eff_rows])
st.header(f"식사 포함은 가격이 {pct(T.loc['H3', 'estimate'], 0)} 높고 취소는 같아서, 객실박당 {won(meal_d)}이 더 남는다",
          anchor="s4", divider="gray")
specs = [("1박 가격 프리미엄", "같은 셀 대비 1박 가격 (+%)", ".0f", "{:+.1f}%"),
         ("취소 상태 비중 차이", "취소 상태 비중 차이 (%p)", ".1f", "{:+.1f}%p"),
         ("객실박당 취소 반영 금액 차이", "객실박당 취소 반영 금액 차이 (원)", ",.0f", "{:+,.0f}원")]
cols = st.columns(3)
for (metric, xt, xf, lf), col in zip(specs, cols):
    sub = eff[eff.metric == metric].copy()
    sub["label"] = [f"{r.offer} · {lf.format(r.est)}" for r in sub.itertuples()]
    col.markdown(f"**{metric}**")
    col.altair_chart(ci_chart(sub, "label", "est", "lo", "hi", xt, xf, color="offer", height=120), width="stretch")
interp(
    f"같은 호텔·월·객실 상품에서 식사 포함의 1박 가격은 {pct(T.loc['H3', 'estimate'])} 높고(95% CI {pct(T.loc['H3', 'ci_low'])}~"
    f"{pct(T.loc['H3', 'ci_high'])}), 취소 상태 비중 차이는 {pp(T.loc['H5', 'estimate'] * 100)}(CI {T.loc['H5', 'ci_low'] * 100:+.1f}~"
    f"{T.loc['H5', 'ci_high'] * 100:+.1f}%p)로 유의하지 않습니다.",
    f"그래서 객실박당 취소 반영 금액이 미포함 {won(meal_k)}보다 {signed_won(meal_d)}({meal_d / meal_k:+.1%}) 높습니다"
    f"(CI {signed_won(params.loc['식사 포함', 'delta_low'])}~{signed_won(params.loc['식사 포함', 'delta_high'])}, "
    f"호텔 {int(T.loc['H5b', 'n_hotels'])}개·{int(T.loc['H5b', 'n_bookings']):,}건).",
    f"금액 차이({meal_d / meal_k:+.1%})가 가격 차이보다 큰 것은 같은 셀 안의 금액 기준 유지 비율이 식사 {pct(dec.amount_retention_meal)}, "
    f"미포함 {pct(dec.amount_retention_nomeal)}로 약간 높기 때문입니다({1 + dec.adr_premium:.3f} × {dec.amount_retention_meal / dec.amount_retention_nomeal:.3f} − 1 "
    f"≈ {dec.implied_kept_premium:+.1%}). 이 유지율 차이는 유의하지 않으므로, 계획에는 취소가 같다고 가정한 보수적 값 {signed_won(meal_dc)}도 함께 씁니다(6장).",
    f"상위 등급은 1박 가격 {pct(T.loc['H2', 'estimate'])}, 취소 {pp(T.loc['H4', 'estimate'] * 100)}로 같은 방향이지만, "
    f"금액 차이 {signed_won(tier_d)}의 CI가 {signed_won(params.loc['상위 등급', 'delta_low'])}~{signed_won(params.loc['상위 등급', 'delta_high'])}로 "
    f"0을 겨우 포함합니다(Holm 보정 p = {T.loc['H7', 'p_holm']:.2f}).",
    "따라서 식사 업셀을 1순위 실험 후보로 둡니다. 단, 식사를 고른 예약은 여행 목적이 다를 수 있어 제안 효과로 단정하지 않습니다.")
footer("가격: log(1박 가격) 셀 고정효과 회귀, exp(계수)−1 • 취소: 선형확률모형 • 금액: 객실박 가중 회귀 • 모두 호텔 군집 표준오차(t)",
       "식사 비교 셀 = 호텔×체크인 월×객실 상품(식사 포함·미포함 모두 있고 10건 이상) • 등급 비교 셀 = 호텔×체크인 월×식사",
       "주 가설 5개(H2·H3·H4·H5·H7) Holm 보정, 식사 금액 차이(H5b)는 보정 대상 밖이지만 포함해도 보정 p ≤ 0.005")
contract({"X": "패널별 단위가 다름(%, %p, 원) → 단위마다 별도 차트, 0 기준선", "Y": "상품 (값 포함)",
          "색": "식사 포함 = 파랑, 상위 등급 = 주황 (모든 페이지 동일)", "점과 선": "추정치와 95% 신뢰구간"})
with st.expander("표 보기"):
    st.dataframe(eff[["metric", "offer", "est", "lo", "hi", "n", "hotels", "h"]], hide_index=True, column_config={
        "metric": "지표", "offer": "상품", "est": st.column_config.NumberColumn("추정치", format="%.1f"),
        "lo": st.column_config.NumberColumn("95% CI 하한", format="%.1f"), "hi": st.column_config.NumberColumn("95% CI 상한", format="%.1f"),
        "n": st.column_config.NumberColumn("예약 수", format="%d"), "hotels": "호텔 수", "h": "가설"})
    st.caption("가격 프리미엄은 %, 취소 차이는 %p, 금액 차이는 원 단위입니다.")

# ---------------------------------------------------------------- 5
def coef_table(h, strip):
    t = tests[tests.hypothesis == h].copy()
    t["cond"] = t.question.str.split(": ").str[1].str.replace(strip, "", regex=False).str.strip()
    t[["est", "lo", "hi"]] = t[["estimate", "ci_low", "ci_high"]] * 100
    t["label"] = [f"{r.cond} · {r.est:+.1f}%p" for r in t.itertuples()]
    return t


h1 = coef_table("H1", "")
h1 = h1[h1.term.isin(["stay_2", "stay_3", "stay_4p", "multi_room", "weekend_checkin"])]  # 보고서와 같은 항목 (플랜 항목은 표본이 작아 CI가 ±20%p 이상)
h6 = coef_table("H6", "(vs 해당 없음/1박)")
h6_4p = h6[h6.term == "stay_4p"].iloc[0]
h6_mr = h6[h6.term == "multi_room"].iloc[0]
h1_2, h1_3 = h1[h1.term == "stay_2"].iloc[0], h1[h1.term == "stay_3"].iloc[0]
st.header(f"누구에게: 연박 예약이 상위 등급을 더 고르고, 4박 이상 예약은 취소가 {h6_4p.est:.1f}%p 더 많다", anchor="s5", divider="gray")
col = st.columns(2)
col[0].markdown("**상위 등급 선택 비중의 차이 (같은 호텔·월·식사 셀 안)**")
col[0].altair_chart(ci_chart(h1, "label", "est", "lo", "hi", "기준(1박·해당 없음) 대비 상위 등급 선택 비중 차이 (%p)", ".0f",
                             sig_hollow=True), width="stretch")
col[1].markdown("**취소 상태 비중의 차이 (같은 호텔·월 셀 안)**")
col[1].altair_chart(ci_chart(h6, "label", "est", "lo", "hi", "기준(1박·해당 없음) 대비 취소 상태 비중 차이 (%p)", ".0f",
                             sig_hollow=True), width="stretch")
st.caption("채운 점: 95% CI가 0을 포함하지 않음 • 빈 점: 0을 포함")
interp(
    f"같은 셀에서 상위 등급 선택 비중은 1박 대비 2박 {h1_2.est:+.1f}%p(CI {h1_2.lo:+.1f}~{h1_2.hi:+.1f}), "
    f"3박 {h1_3.est:+.1f}%p(CI {h1_3.lo:+.1f}~{h1_3.hi:+.1f}) 높습니다. 금·토 체크인과 객실 2개 이상은 차이가 유의하지 않습니다.",
    f"같은 호텔·월에서 4박 이상 예약의 취소 상태 비중은 1박보다 {h6_4p.est:+.1f}%p(CI {h6_4p.lo:+.1f}~{h6_4p.hi:+.1f}), "
    f"객실 2개 이상은 {h6_mr.est:+.1f}%p(CI {h6_mr.lo:+.1f}~{h6_mr.hi:+.1f})입니다.",
    f"4박 이상 예약의 1건당 평균 판매금액은 {won(stay.loc[stay.stay == '4박+', 'sale_mean'].iat[0])}로 1박"
    f"({won(stay.loc[stay.stay == '1박', 'sale_mean'].iat[0])})의 "
    f"{stay.loc[stay.stay == '4박+', 'sale_mean'].iat[0] / stay.loc[stay.stay == '1박', 'sale_mean'].iat[0]:.1f}배라, 같은 1%p 취소도 그만큼 큰 손실입니다.",
    "따라서 등급 업셀 실험은 2박 이상 예약을, 취소 관리는 4박 이상 예약을 우선 대상으로 합니다. "
    "단, 보정하지 않은 탐색 결과이며, 이미 스스로 상위 등급을 고르는 집단이 제안에 더 잘 반응한다는 뜻은 아닙니다.")
footer("왼쪽: B 모집단 셀(호텔×월×식사) 고정효과 선형확률모형, 결과 = 상위 등급 여부 • 오른쪽: 전체 분석 대상 셀(호텔×월) 고정효과 선형확률모형, 결과 = 취소 여부",
       "기준 범주: 1박, 해당 조건 없음 • 호텔 군집 표준오차(t) • 탐색 가설(다중검정 보정 없음)",
       f"출처: {SOURCE}")
contract({"X": "기준 대비 차이(%p), 0 기준선", "Y": "예약 조건 (값 포함)", "점 모양": "채움 = CI가 0 제외, 빈 점 = 0 포함",
          "모집단": f"왼쪽 {int(h1.n_bookings.iat[0]):,}건·호텔 {int(h1.n_hotels.iat[0])}개, 오른쪽 {int(h6.n_bookings.iat[0]):,}건·호텔 {int(h6.n_hotels.iat[0])}개"})

# ---------------------------------------------------------------- 6
st.header(f"같은 이탈을 일으킨다면, 식사 업셀은 등급 업셀보다 {tier_mult / meal_mult_c:.1f}~{tier_mult / meal_mult:.1f}배 낮은 수락률로 본전이다",
          anchor="s6", divider="gray")
grid = pd.DataFrame({"a": [i / 1000 for i in range(0, 51)]})
curves = pd.concat([
    grid.assign(offer="식사 포함", scenario="관측 Δ", r=grid.a * meal_mult, r_lo=grid.a * meal_k / params.loc["식사 포함", "delta_high"],
                r_hi=grid.a * meal_k / params.loc["식사 포함", "delta_low"]),
    grid.assign(offer="식사 포함", scenario="보수적 Δ (취소 동일 가정)", r=grid.a * meal_mult_c, r_lo=None, r_hi=None),
    grid.assign(offer="상위 등급", scenario="관측 Δ", r=grid.a * tier_mult, r_lo=grid.a * tier_k / params.loc["상위 등급", "delta_high"], r_hi=None),
])
ctrl = st.columns([1, 1, 1, 1])
a_sel = ctrl[0].slider("제안 때문에 추가로 예약을 포기하는 비율 (a)", 0.0, 5.0, 1.0, 0.1, format="%.1f%%", key="a_sel") / 100
offer_sel = ctrl[1].radio("상품", ["식사 포함", "상위 등급"], horizontal=True, key="offer_sel")
delta_mode = ctrl[2].radio("Δ 가정", ["관측", "보수적"], horizontal=True, key="delta_mode",
                           help="보수적: 취소가 같다고 가정한 K × 가격 프리미엄과 관측 Δ 중 작은 값. 등급은 두 값이 같습니다.")
r_sel = ctrl[3].slider("예상 수락률 (r)", 0.0, 40.0, 10.0, 0.5, format="%.1f%%", key="r_sel") / 100
k_sel = params.loc[offer_sel, "k_base"]
d_sel = params.loc[offer_sel, "delta" if delta_mode == "관측" else "delta_cons"]
r_star = a_sel * k_sel / d_sel
net = (r_sel * d_sel - a_sel * k_sel) * 1000
band = alt.Chart(curves[(curves.offer == "식사 포함") & (curves.scenario == "관측 Δ")]).mark_area(opacity=0.15, color=SLOT1).encode(
    x="a:Q", y="r_lo:Q", y2="r_hi:Q")
line = alt.Chart(curves).mark_line(strokeWidth=2).encode(
    x=alt.X("a:Q", title="추가 예약 포기 비율 a (%)", axis=alt.Axis(format=".0%")),
    y=alt.Y("r:Q", title="손익분기 수락률 r* (%)", axis=alt.Axis(format=".0%"), scale=alt.Scale(domain=[0, 0.45], clamp=True)),
    color=alt.Color("offer:N", scale=OFFER_COLOR, legend=alt.Legend(title=None, orient="top")),
    strokeDash=alt.StrokeDash("scenario:N", scale=alt.Scale(domain=["관측 Δ", "보수적 Δ (취소 동일 가정)"], range=[[1, 0], [6, 4]]),
                              legend=alt.Legend(title=None, orient="top")),
    detail="scenario:N",
    tooltip=[alt.Tooltip("offer:N", title="상품"), alt.Tooltip("scenario:N", title="Δ 가정"),
             alt.Tooltip("a:Q", title="추가 포기 비율", format=".1%"), alt.Tooltip("r:Q", title="손익분기 수락률", format=".1%")])
vline = alt.Chart(pd.DataFrame({"a": [a_sel]})).mark_rule(color=MUTED, strokeWidth=1).encode(x="a:Q")
st.altair_chart((band + line + vline).properties(height=320), width="stretch")
m = st.columns(3)
m[0].metric(f"{offer_sel} 손익분기 수락률", pct(r_star), help=f"r* = a × {won(k_sel)} ÷ {won(d_sel)}")
m[1].metric("선택한 예상 수락률", pct(r_sel), delta=f"{(r_sel - r_star) * 100:+.1f}%p vs 손익분기", delta_color="normal")
m[2].metric("1박 1실 예약 의향 1,000건당 순 변화", signed_won(net), help="(r × Δ − a × K) × 1,000")
interp(
    f"손익분기 수락률은 r* = a × 기준 금액 ÷ 수락 시 증가 금액입니다. 식사는 {won(meal_k)} ÷ {won(meal_d)} = {meal_mult:.1f}×a, "
    f"등급은 {won(tier_k)} ÷ {won(tier_d)} = {tier_mult:.1f}×a입니다. 식사를 보수적으로(취소 동일 가정, Δ {won(meal_dc)}) 보면 {meal_mult_c:.1f}×a입니다.",
    f"추가 포기 비율이 1%라면 본전 수락률은 식사 {pct(0.01 * meal_mult)}(보수적 {pct(0.01 * meal_mult_c)}), 등급 {pct(0.01 * tier_mult)}입니다. "
    f"지금 선택한 조건(a {pct(a_sel)}, r {pct(r_sel)}, Δ {delta_mode})에서 {offer_sel}은 1,000건당 {signed_won(net)}입니다.",
    "보수적 가정에서도 식사의 본전 문턱이 더 낮으므로, 같은 화면 자원이라면 식사 업셀을 먼저 실험합니다.",
    f"단, 증가 금액(Δ)은 관찰 차이를 가정값으로 쓴 것입니다. 등급의 Δ 하한({signed_won(params.loc['상위 등급', 'delta_low'])})을 쓰면 본전이 성립하지 않습니다. "
    "음영은 식사 관측 Δ의 95% CI에 따른 범위입니다.")
footer("r* = a × K ÷ Δ • K: 기준 상품 객실박당 취소 반영 금액(식사 = 같은 셀의 미포함, 등급 = 스탠다드) • Δ: 수락 시 객실박당 증가(식사 H5b, 등급 H7)",
       f"보수적 Δ = min(관측 Δ, K × 1박 가격 프리미엄): 식사 {won(meal_k)} × {pct(T.loc['H3', 'estimate'])} ≈ {won(meal_dc)}, "
       f"등급은 관측 Δ({won(tier_d)})가 더 작아 그대로",
       "할인·개발 비용 0 가정. 수수료율은 양변에 곱해져 r*에 영향 없음 • 순 변화 = (r×Δ − a×K) × 1,000, 1박 1실 예약 기준",
       "시나리오 모델 결과이며 관측값이 아님")
contract({"X": "추가 예약 포기 비율 a, 0~5%", "Y": "손익분기 수락률 r* = a×K÷Δ, 0~45%(상단 고정)",
          "선": "상품별 r*, 식사 = 파랑, 등급 = 주황 • 실선 = 관측 Δ, 점선 = 보수적 Δ(가정 시나리오)",
          "음영": "식사 관측 Δ의 95% CI(하한~상한)로 계산한 r* 범위",
          "세로선": "슬라이더로 선택한 a"})

# ---------------------------------------------------------------- 7
st.header("판정은 금액 하나가 아니라 수락률·포기율·취소로 나눠서 한다", anchor="s7", divider="gray")
amt = ss[ss.offer != "등급 업셀: 상위 등급 선택률(보조 지표)"].pivot(index="offer", columns="accept_rate", values="n_per_arm_bookings")
rate = ss[ss.offer == "등급 업셀: 상위 등급 선택률(보조 지표)"].set_index("accept_rate").n_per_arm_bookings
tbl = pd.concat([amt.rename(index={"등급 업셀(상위 등급)": "금액 지표 · 등급 업셀", "식사 포함 업셀": "금액 지표 · 식사 업셀"}),
                 pd.DataFrame([rate.values], index=["선택률 지표 · 등급 업셀"], columns=rate.index)])
tbl.columns = [f"수락률 {c:.0%}" for c in tbl.columns]
nit = ni.pivot(index="offer", columns="baseline_completion", values="n_per_arm_sessions")
nit.columns = [f"기준 완료율 {c:.0%}" for c in nit.columns]
margins = ni.drop_duplicates("offer").set_index("offer")
nit.insert(0, "허용 포기율", [f"{margins.loc[o, 'margin_pp']:.2f}%p (= 10% ÷ {margins.loc[o, 'multiplier']:.1f})" for o in nit.index])
nit = nit.rename(index={"식사 포함 업셀": "식사 업셀 (관측 Δ)", "식사 포함 업셀(보수적)": "식사 업셀 (보수적 Δ)", "등급 업셀(상위 등급)": "등급 업셀"})
col = st.columns(2)
col[0].markdown("**금액 하나로 판정할 때: 실험군당 필요한 예약 수**")
col[0].dataframe(tbl, column_config={c: st.column_config.NumberColumn(c, format="localized") for c in tbl.columns})
col[1].markdown("**추가 포기율을 비열등성으로 판정할 때: 실험군당 필요한 세션 수 (관측 수락률 10% 가정)**")
col[1].dataframe(nit, column_config={c: st.column_config.NumberColumn(c, format="localized") for c in nit.columns if c != "허용 포기율"})
meal_ni = ni[ni.offer == "식사 포함 업셀"].n_per_arm_sessions
meal_ni_c = ni[ni.offer == "식사 포함 업셀(보수적)"].n_per_arm_sessions
tier_ni = ni[ni.offer == "등급 업셀(상위 등급)"].n_per_arm_sessions
interp(
    f"객실박당 취소 반영 금액 하나로 판정하면, 수락률 10% 가정에서 실험군당 식사 {tbl.loc['금액 지표 · 식사 업셀', '수락률 10%']:,.0f}건, "
    f"등급 {tbl.loc['금액 지표 · 등급 업셀', '수락률 10%']:,.0f}건이 필요합니다. 이 데이터 규모({kpi.bookings:,.0f}건)보다 큽니다. "
    "금액이 취소(0원)와 유지(1박 가격)로 갈려 분산이 크기 때문입니다.",
    "수락률(r)은 처치군 세션만으로 재므로 수백 세션이면 충분합니다. 판정에 필요한 추가 포기율(a)은 예약 완료율의 작은 차이라서 더 많이 필요합니다. "
    f"허용폭을 '관측 수락률 ÷ 본전 배수'로 두고 비열등성 검정으로 판정하면, 실험군당 식사 {meal_ni.min():,}~{meal_ni.max():,}세션"
    f"(보수적 {meal_ni_c.min():,}~{meal_ni_c.max():,}), 등급 {tier_ni.min():,}~{tier_ni.max():,}세션입니다.",
    "따라서 수락률, 추가 포기율, 수락 예약의 취소 상태 비중을 각각 측정해 판정합니다. 가장 불리한 가정끼리 비교해도 필요한 표본이 식사는 약 "
    f"{tbl.loc['금액 지표 · 식사 업셀', '수락률 10%'] / meal_ni_c.max():.0f}분의 1, 등급은 약 "
    f"{tbl.loc['금액 지표 · 등급 업셀', '수락률 10%'] / tier_ni.max():.0f}분의 1입니다(세션 수는 예약 수 이상이므로 보수적인 비교). "
    "금액은 누적 관찰로 확인합니다.",
    "단, 기준 예약 완료율은 세션 데이터가 없어 10~50%로 가정했습니다. 분해 판정은 수락 예약의 금액 증가가 Δ와 비슷하다는 가정에 기대므로, 수락 예약의 취소 결과까지 추적합니다.")
footer("금액 지표 표본: 2 × ((z0.975 + z0.8) × σ ÷ (r × Δ))², σ = 예약 단위 객실박당 취소 반영 금액 표준편차 • 호텔×월 층화 시 분산 24.5% 감소(표본 약 0.75배)",
       "추가 포기율 표본: 단측 비열등성(α 0.05, 검정력 80%), n = 2 × (z0.95 + z0.8)² × p(1−p) ÷ 허용폭², p = 기준 예약 완료율(가정)",
       "선택률 표본: 기준 상위 등급 선택 비중 26.7%에서 +r×(1−26.7%) 검출, 두 비율 검정 • 실험 대상 세션 유입량이 없어 기간은 산출하지 않음")

st.markdown("**실행 계획**")
st.table(pd.DataFrame([
    ["1", "식사 포함 업셀 A/B 테스트", "식사 미포함 객실을 고른 예약 세션 (같은 객실의 식사 포함 상품이 있는 호텔)",
     f"추가 포기율이 관측 수락률 ÷ {meal_mult_c:.1f}(보수적 배수) 이내임을 비열등성으로 확인, 수락 예약 취소 상태 비중 +3%p 이내"],
    ["2", "등급 업셀 A/B 테스트", "2박 이상 예약 세션 (상위 등급 상품이 있는 호텔)",
     f"추가 포기율이 관측 수락률 ÷ {tier_mult:.1f} 이내임을 비열등성으로 확인, 수락 예약 취소 상태 비중 +3%p 이내"],
    ["3", "장기 숙박 취소 관리 검토", "4박 이상 예약", "체크인 전 리마인드·취소 기한 안내 정책을 별도 실험으로 검증"],
    ["4", "측정 인프라", "업셀 실험 전체", "1차 실험 사이트 이벤트 재사용 + upsell_offer_view·upsell_accept 추가, 예약 상태를 세션 ID로 연결"],
    ["5", "데이터 보완 요청", "데이터 제공처", "예약일, 상태 기준일, 수수료율, SalePrice 의미 확인"],
], columns=["순위", "액션", "대상", "판정 기준"]).set_index("순위"))

# ---------------------------------------------------------------- 8
st.header("한계와 다음 단계", anchor="s8", divider="gray")
st.table(pd.DataFrame([
    ["노출·행동 기록 없음", "모든 결과는 관찰 차이이며 업셀 제안의 효과가 아님", "실험(7장)으로 검증"],
    ["자기선택", "식사·상위 등급을 고른 예약은 목적·인원·예산이 다를 수 있음", "셀 고정과 통제 변수로 일부만 보정"],
    ["표본 범위", f"등급 분석은 호텔 {int(adj.hotels)}개, 예약 {int(adj.n):,}건에서만 가능", "등급 판정 사전 보강으로 범위 확대"],
    ["추출일·상태 기준일 미확인", "'최종 취소율'이 아닌 '추출 시점 취소 상태 비중'", "데이터 제공처에 확인 요청"],
    ["월별 취소 경사의 원인 미확인", "예약일을 믿을 수 없어 리드타임과 추출 방식 효과를 구분 못 함", "예약일 확보 후 재분석"],
    ["SalePrice 의미·수수료 미확인", "금액은 OTA 수익이 아니라 예약금액 기준", "수수료율 확보 후 환산"],
    ["B2B 데이터 가능성", "소비자 OTA 행동과 다를 수 있음", "채널 차이를 결론에 명시"],
], columns=["한계", "영향", "다음 단계"]).set_index("한계"))

# ---------------------------------------------------------------- 9
st.header("부록", anchor="s9", divider="gray")
t1, t2, t3, t4, t5 = st.tabs(["정제 흐름·품질", "고가 객실 정의", "지표 정규화", "민감도", "성급별 차이"])
with t1:
    st.dataframe(flow.rename(columns={"step": "단계", "rows": "건수", "note": "비고"}), hide_index=True)
    st.dataframe(quality.rename(columns={"check": "점검", "result": "결과"}), hide_index=True)
with t2:
    st.dataframe(defs, hide_index=True, column_config={
        "definition": "정의", "rule": "규칙", "bookings": st.column_config.NumberColumn("예약 수", format="localized"),
        "share": st.column_config.NumberColumn("분석 대상 대비", format="percent"), "hotels": "호텔 수",
        "same_tier_share": st.column_config.NumberColumn("고가-기준 쌍 중 이름 등급이 같은 비중", format="percent"), "status": "용도"})
    st.caption("가격 기준(A)의 고가 객실은 대부분 같은 등급 안의 침대 구성·인원 차이였기 때문에, 등급 기준(B)을 채택했습니다.")
with t3:
    st.dataframe(stay[["stay", "bookings", "kept_per_booking", "kept_per_rn", "sale_mean"]], hide_index=True, column_config={
        "stay": "숙박일수", "bookings": st.column_config.NumberColumn("예약 수", format="localized"),
        "kept_per_booking": st.column_config.NumberColumn("예약 1건당 취소 반영 금액(원)", format="localized"),
        "kept_per_rn": st.column_config.NumberColumn("객실박당 취소 반영 금액(원)", format="localized"),
        "sale_mean": st.column_config.NumberColumn("1건당 평균 판매금액(원)", format="localized")})
    st.caption("예약 1건당 금액은 숙박일수에 비례하므로, 주 지표를 객실박당으로 정규화했습니다.")
with t4:
    st.dataframe(sens[["hypothesis", "type", "estimate", "ci_low", "ci_high", "p_value", "unit", "n_bookings", "n_hotels", "note"]],
                 hide_index=True, column_config={
                     "hypothesis": "가설", "type": "점검", "estimate": st.column_config.NumberColumn("추정치", format="%.4f"),
                     "ci_low": st.column_config.NumberColumn("CI 하한", format="%.4f"), "ci_high": st.column_config.NumberColumn("CI 상한", format="%.4f"),
                     "p_value": st.column_config.NumberColumn("p", format="%.3f"), "unit": "단위", "n_bookings": "예약 수",
                     "n_hotels": "호텔 수", "note": "비고"})
    st.caption("H2는 비율(0.24 = +24%), H4는 비율 차이(0.023 = +2.3%p), H7은 원/객실박, S3는 오즈비입니다. "
               "S4(통제 없음)가 큰 이유는 스탠다드 쪽에 저렴한 1인실이 많아서이며, 통제 추정을 채택했습니다.")
with t5:
    st.dataframe(het, hide_index=True, column_config={
        "grade_group": "성급", "n": "예약 수", "hotels": "호텔 수", "upper_n": "상위 등급 예약",
        "price_premium": st.column_config.NumberColumn("1박 가격 프리미엄", format="percent"),
        "H4_pp": st.column_config.NumberColumn("취소 차이(%p)", format="%.1f"), "H4_ci_pp": "취소 차이 CI",
        "H7_won_per_rn": st.column_config.NumberColumn("금액 차이(원/객실박)", format="localized"), "H7_ci": "금액 차이 CI"})
    st.caption("5성은 프리미엄과 금액 차이가 가장 크지만 호텔이 적어 신뢰구간이 매우 넓습니다(탐색).")
