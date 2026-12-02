from __future__ import annotations

import shutil
import tempfile
import zipfile
from pathlib import Path

import pandas as pd
import shapefile
from pyproj import CRS, Transformer
from shapely.geometry import shape
from shapely.ops import transform


PROJECT_ROOT = (Path(__file__).resolve().parent / "../../03_python(파이썬)/day18(18일차)/roastery-location-analysis").resolve()
RAW_ROOT = PROJECT_ROOT / "data" / "raw"
OUTPUT_DIR = PROJECT_ROOT / "artifacts" / "preprocessing"

FOREIGNER_ZIP = RAW_ROOT / "250_FORN_TEMP_202606.zip"
GRID_ZIP = RAW_ROOT / "seoul_250m_grid.zip"
TRADE_AREA_DIR = RAW_ROOT / "extracted" / "seoul_trade_area_boundaries"

TARGET_HOURS = {11, 12, 13, 14}
SALES_WEIGHT = 0.8
FOREIGNER_WEIGHT = 0.2


def clean_geometry(raw_shape):
    geom = shape(raw_shape.__geo_interface__)
    if not geom.is_valid:
        geom = geom.buffer(0)
    return geom


def load_weekday_lunch_foreigner_mean() -> tuple[pd.DataFrame, dict[str, int]]:
    if not FOREIGNER_ZIP.exists():
        raise FileNotFoundError(f"외국인 생활인구 원본이 없습니다: {FOREIGNER_ZIP}")

    total_sum: pd.Series | None = None
    total_count: pd.Series | None = None
    used_dates: list[pd.Timestamp] = []
    suppressed_rows = 0
    selected_rows = 0

    with zipfile.ZipFile(FOREIGNER_ZIP) as archive:
        csv_entries = sorted(
            (
                entry
                for entry in archive.infolist()
                if entry.filename.lower().endswith(".csv")
            ),
            key=lambda entry: entry.filename,
        )
        for entry in csv_entries:
            date_text = Path(entry.filename).stem.rsplit("_", maxsplit=1)[-1]
            date = pd.to_datetime(date_text, format="%Y%m%d")
            if date.weekday() >= 5:
                continue

            with archive.open(entry) as source:
                daily = pd.read_csv(
                    source,
                    encoding="cp949",
                    usecols=["일자", "시간", "250M격자", "생활인구합계"],
                    dtype={"일자": "string", "250M격자": "string"},
                    low_memory=False,
                    index_col=False,
                )

            daily["시간"] = pd.to_numeric(daily["시간"], errors="coerce")
            daily = daily[daily["시간"].isin(TARGET_HOURS)].copy()
            numeric_population = pd.to_numeric(
                daily["생활인구합계"], errors="coerce"
            )
            suppressed_rows += int(numeric_population.isna().sum())
            daily["생활인구합계"] = numeric_population.fillna(0.0)
            daily["250M격자"] = daily["250M격자"].str.strip()

            grid_hour = daily.groupby(
                ["250M격자", "시간"], as_index=False
            )["생활인구합계"].sum()
            grouped = grid_hour.groupby("250M격자")["생활인구합계"].agg(
                관측합계="sum",
                관측수="count",
            )
            if total_sum is None:
                total_sum = grouped["관측합계"]
                total_count = grouped["관측수"]
            else:
                total_sum = total_sum.add(grouped["관측합계"], fill_value=0)
                total_count = total_count.add(grouped["관측수"], fill_value=0)

            used_dates.append(date)
            selected_rows += len(daily)

    if total_sum is None or total_count is None:
        raise ValueError("평일 11~14시 외국인 생활인구 관측값을 찾지 못했습니다.")

    expected_observations = len(used_dates) * len(TARGET_HOURS)
    result = pd.concat(
        [
            (total_sum / expected_observations).rename(
                "평일_11_14시_단기체류외국인_평균"
            ),
            total_count.astype(int).rename("관측수"),
        ],
        axis=1,
    ).reset_index(names="250M격자")
    quality = {
        "사용일수": len(used_dates),
        "선택행수": selected_rows,
        "비공개값행수": suppressed_rows,
        "최소관측수": int(result["관측수"].min()),
        "최대관측수": int(result["관측수"].max()),
        "격자별기대관측수": expected_observations,
    }
    return result, quality


def load_grid_geometries(target_cell_ids: set[str]) -> tuple[list[dict], CRS]:
    temp_dir = Path(tempfile.mkdtemp(prefix="seoul_250m_grid_"))
    try:
        with zipfile.ZipFile(GRID_ZIP) as archive:
            archive.extractall(temp_dir)

        shp_path = next(temp_dir.rglob("*.shp"))
        grid_crs = CRS.from_wkt(shp_path.with_suffix(".prj").read_text())
        reader = shapefile.Reader(str(shp_path), encoding="utf-8")
        rows = []
        for index, record in enumerate(reader.iterRecords()):
            values = record.as_dict()
            cell_id = values["CELL_ID"].strip()
            if cell_id not in target_cell_ids:
                continue
            geom = clean_geometry(reader.shape(index))
            rows.append(
                {
                    "250M격자": cell_id,
                    "geometry": geom,
                    "격자면적_m2": geom.area,
                }
            )
        reader.close()
        return rows, grid_crs
    finally:
        shutil.rmtree(temp_dir, ignore_errors=True)


def load_candidate_geometries(
    candidate_codes: set[int], target_crs: CRS
) -> dict[int, object]:
    shp_path = next(TRADE_AREA_DIR.glob("*.shp"))
    source_crs = CRS.from_wkt(shp_path.with_suffix(".prj").read_text(errors="ignore"))
    transformer = Transformer.from_crs(source_crs, target_crs, always_xy=True).transform

    reader = shapefile.Reader(str(shp_path), encoding="utf-8")
    candidates = {}
    for index, record in enumerate(reader.iterRecords()):
        values = record.as_dict()
        code = int(values["TRDAR_CD"])
        if code not in candidate_codes:
            continue
        candidates[code] = transform(transformer, clean_geometry(reader.shape(index)))
    reader.close()
    return candidates


def aggregate_foreigner_to_trade_areas(
    candidates: pd.DataFrame, grid_means: pd.DataFrame
) -> pd.DataFrame:
    population_by_grid = grid_means.set_index("250M격자")[
        "평일_11_14시_단기체류외국인_평균"
    ].to_dict()
    grid_rows, grid_crs = load_grid_geometries(set(population_by_grid))
    candidate_geometries = load_candidate_geometries(
        set(candidates["상권_코드"].astype(int)), grid_crs
    )

    rows = []
    for code, trade_geom in candidate_geometries.items():
        estimated_population = 0.0
        intersecting_grids = 0
        minx, miny, maxx, maxy = trade_geom.bounds
        for grid in grid_rows:
            grid_geom = grid["geometry"]
            gx1, gy1, gx2, gy2 = grid_geom.bounds
            if gx2 <= minx or gx1 >= maxx or gy2 <= miny or gy1 >= maxy:
                continue
            if not trade_geom.intersects(grid_geom):
                continue
            overlap_area = trade_geom.intersection(grid_geom).area
            if overlap_area <= 0:
                continue
            estimated_population += (
                population_by_grid[grid["250M격자"]]
                * overlap_area
                / grid["격자면적_m2"]
            )
            intersecting_grids += 1

        trade_area_ha = trade_geom.area / 10_000
        rows.append(
            {
                "상권_코드": code,
                "교차_250m격자수": intersecting_grids,
                "평일_11_14시_단기체류외국인_추정": estimated_population,
                "평일_11_14시_단기체류외국인_밀도_명_ha": (
                    estimated_population / trade_area_ha if trade_area_ha else pd.NA
                ),
            }
        )
    return pd.DataFrame(rows)


def percentile_score(series: pd.Series) -> pd.Series:
    valid = series.dropna()
    if len(valid) <= 1:
        return pd.Series(100.0, index=series.index)
    ranks = series.rank(method="average", ascending=True)
    return (ranks - 1) / (len(valid) - 1) * 100


def score_candidates(
    base_candidates: pd.DataFrame, foreigner_metrics: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame]:
    office_candidates = base_candidates[
        base_candidates["오피스형_필터통과"]
        & base_candidates["점포당_월평균_추정매출_원"].notna()
    ].copy()
    scored = office_candidates.merge(
        foreigner_metrics,
        on="상권_코드",
        how="left",
        validate="one_to_one",
    )
    scored["매출점수_0_100"] = percentile_score(
        scored["점포당_월평균_추정매출_원"]
    )
    scored["외국인유입지수_0_100"] = percentile_score(
        scored["평일_11_14시_단기체류외국인_밀도_명_ha"]
    )
    scored["종합점수_0_100"] = (
        scored["매출점수_0_100"] * SALES_WEIGHT
        + scored["외국인유입지수_0_100"] * FOREIGNER_WEIGHT
    )
    scored = scored.sort_values(
        ["종합점수_0_100", "점포당_월평균_추정매출_원"],
        ascending=False,
    ).reset_index(drop=True)
    scored["외국인지표_반영_추천순위"] = range(1, len(scored) + 1)
    scored["외국인지표_반영_최종5개"] = (
        scored["외국인지표_반영_추천순위"] <= 5
    )
    top5 = scored[scored["외국인지표_반영_최종5개"]].copy()
    return scored, top5


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    base_path = OUTPUT_DIR / "04_candidate_trade_areas_ranked.csv"
    base_candidates = pd.read_csv(base_path, encoding="utf-8-sig")

    grid_means, quality = load_weekday_lunch_foreigner_mean()
    foreigner_metrics = aggregate_foreigner_to_trade_areas(
        base_candidates[base_candidates["오피스형_필터통과"]].copy(),
        grid_means,
    )
    scored, top5 = score_candidates(base_candidates, foreigner_metrics)

    foreigner_metrics.to_csv(
        OUTPUT_DIR / "07_foreigner_inflow_index.csv",
        index=False,
        encoding="utf-8-sig",
    )
    scored.to_csv(
        OUTPUT_DIR / "08_candidate_trade_areas_foreigner_scored.csv",
        index=False,
        encoding="utf-8-sig",
    )
    top5.to_csv(
        OUTPUT_DIR / "09_top5_foreigner_adjusted.csv",
        index=False,
        encoding="utf-8-sig",
    )

    print("외국인 생활인구 품질:", quality)
    print(
        top5[
            [
                "외국인지표_반영_추천순위",
                "자치구",
                "상권_코드_명",
                "점포당_월평균_추정매출_원",
                "평일_11_14시_단기체류외국인_밀도_명_ha",
                "외국인유입지수_0_100",
                "종합점수_0_100",
            ]
        ].to_string(index=False)
    )


if __name__ == "__main__":
    main()
