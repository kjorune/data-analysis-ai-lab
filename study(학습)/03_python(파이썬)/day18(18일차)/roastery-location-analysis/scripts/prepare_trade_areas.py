from __future__ import annotations

import gc
import shutil
import tempfile
import zipfile
from pathlib import Path

import pandas as pd
import shapefile
from pyproj import CRS, Transformer
from shapely.geometry import shape
from shapely.ops import transform, unary_union


PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_ROOT = PROJECT_ROOT / "data" / "raw"
OUTPUT_DIR = PROJECT_ROOT / "artifacts" / "preprocessing"

WORKPLACE_QUARTER = 20261
SALES_STORES_QUARTER = 20254
SALES_STORES_YEAR = SALES_STORES_QUARTER // 10
MIN_SEMIINDUSTRIAL_OVERLAP_RATIO = 0.5
TARGET_INDUSTRY = "커피-음료"


def read_csv(path: Path, **kwargs) -> pd.DataFrame:
    return pd.read_csv(path, encoding="cp949", low_memory=False, **kwargs)


def clean_geometry(raw_shape):
    geom = shape(raw_shape.__geo_interface__)
    if not geom.is_valid:
        geom = geom.buffer(0)
    return geom


def extract_public_archives() -> None:
    bundles = {
        "seoul_trade_area_boundaries": {".shp", ".shx", ".dbf", ".prj", ".cpg"},
        f"seoul_trade_area_sales_{SALES_STORES_YEAR}": {".csv"},
        f"seoul_trade_area_stores_{SALES_STORES_YEAR}": {".csv"},
    }
    for name, suffixes in bundles.items():
        directory = OUTPUT_DIR / "extracted" / name
        directory.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(RAW_ROOT / f"{name}.zip") as archive:
            for member in archive.infolist():
                suffix = Path(member.filename).suffix.lower()
                if suffix in suffixes:
                    with archive.open(member) as src, (directory / f"{name}{suffix}").open("wb") as dst:
                        shutil.copyfileobj(src, dst)


def load_seoul_trade_areas() -> tuple[pd.DataFrame, CRS]:
    boundary_dir = OUTPUT_DIR / "extracted" / "seoul_trade_area_boundaries"
    shp_path = next(boundary_dir.glob("*.shp"))
    reader = shapefile.Reader(str(shp_path), encoding="utf-8")

    rows = []
    for index, record in enumerate(reader.iterRecords()):
        values = record.as_dict()
        try:
            geom = clean_geometry(reader.shape(index))
        except Exception:
            continue
        rows.append(
            {
                "상권_코드": int(values["TRDAR_CD"]),
                "상권_코드_명": values["TRDAR_CD_N"],
                "상권_유형_코드": values["TRDAR_SE_C"],
                "상권_유형": values["TRDAR_SE_1"],
                "자치구": values["SIGNGU_CD_"],
                "행정동": values["ADSTRD_CD_"],
                "상권_면적_m2": geom.area,
                "geometry": geom,
            }
        )

    boundary_crs = CRS.from_wkt(shp_path.with_suffix(".prj").read_text(errors="ignore"))
    reader.close()
    return pd.DataFrame(rows), boundary_crs


def load_semiindustrial_geometries(target_crs: CRS):
    zoning_zip = RAW_ROOT / "seoul_urban_zoning_202602.zip"
    temp_dir = tempfile.mkdtemp(prefix="seoul_zoning_")
    with zipfile.ZipFile(zoning_zip) as archive:
        archive.extractall(temp_dir)

    shp_path = next(Path(temp_dir).rglob("*.shp"))
    source_crs = CRS.from_wkt(shp_path.with_suffix(".prj").read_text(errors="ignore"))
    transformer = Transformer.from_crs(source_crs, target_crs, always_xy=True).transform

    reader = shapefile.Reader(str(shp_path), encoding="cp949")
    geometries = []
    for index, record in enumerate(reader.iterRecords()):
        values = record.as_dict()
        if values["DGM_NM"] != "준공업지역":
            continue
        try:
            geom = clean_geometry(reader.shape(index))
        except Exception:
            continue
        geometries.append(transform(transformer, geom))

    reader.close()
    del reader
    gc.collect()
    shutil.rmtree(temp_dir, ignore_errors=True)
    return geometries


def calculate_semiindustrial_overlap() -> pd.DataFrame:
    trade_areas, boundary_crs = load_seoul_trade_areas()
    zones = load_semiindustrial_geometries(boundary_crs)
    zones_union = unary_union(zones)

    overlap_areas = []
    for trade_geom in trade_areas["geometry"]:
        overlap_area = (
            trade_geom.intersection(zones_union).area
            if trade_geom.intersects(zones_union)
            else 0
        )
        overlap_areas.append(overlap_area)

    trade_areas["준공업지역_교차면적_m2"] = overlap_areas
    trade_areas["준공업지역_교차비율"] = (
        trade_areas["준공업지역_교차면적_m2"] / trade_areas["상권_면적_m2"]
    )
    trade_areas["준공업지역_필터통과"] = (
        trade_areas["준공업지역_교차비율"] >= MIN_SEMIINDUSTRIAL_OVERLAP_RATIO
    )
    return trade_areas.drop(columns=["geometry"]).sort_values(
        ["준공업지역_필터통과", "준공업지역_교차비율"],
        ascending=[False, False],
    )


def load_market_metrics(codes: list[int]) -> pd.DataFrame:
    workplace = read_csv(
        RAW_ROOT / "seoul_trade_area_workplace_population_2026Q1.csv"
    )
    workplace = workplace[
        (workplace["기준_년분기_코드"] == WORKPLACE_QUARTER)
        & workplace["상권_코드"].isin(codes)
    ][["상권_코드", "총_직장_인구_수"]]

    sales_path = next(
        (
            OUTPUT_DIR
            / "extracted"
            / f"seoul_trade_area_sales_{SALES_STORES_YEAR}"
        ).glob("*.csv")
    )
    sales = read_csv(sales_path)
    sales = sales[
        (sales["기준_년분기_코드"] == SALES_STORES_QUARTER)
        & sales["상권_코드"].isin(codes)
        & (sales["서비스_업종_코드_명"] == TARGET_INDUSTRY)
    ][
        [
            "상권_코드",
            "당월_매출_금액",
            "주중_매출_금액",
            "주말_매출_금액",
            "시간대_11~14_매출_금액",
        ]
    ]

    stores_path = next(
        (
            OUTPUT_DIR
            / "extracted"
            / f"seoul_trade_area_stores_{SALES_STORES_YEAR}"
        ).glob("*.csv")
    )
    stores = read_csv(stores_path)
    stores = stores.rename(
        columns={
            "stdr_yyqu_cd": "기준_년분기_코드",
            "trdar_cd": "상권_코드",
            "svc_induty_cd_nm": "서비스_업종_코드_명",
            "stor_co": "점포_수",
            "similr_induty_stor_co": "유사_업종_점포_수",
        }
    )
    stores = stores[
        (stores["기준_년분기_코드"] == SALES_STORES_QUARTER)
        & stores["상권_코드"].isin(codes)
        & (stores["서비스_업종_코드_명"] == TARGET_INDUSTRY)
    ][["상권_코드", "점포_수", "유사_업종_점포_수"]]

    return workplace.merge(sales, on="상권_코드", how="left").merge(
        stores, on="상권_코드", how="left"
    )


def classify_office_trade_areas(semiindustrial: pd.DataFrame) -> pd.DataFrame:
    eligible = semiindustrial[semiindustrial["준공업지역_필터통과"]].copy()
    metrics = load_market_metrics(eligible["상권_코드"].tolist())
    result = eligible.merge(metrics, on="상권_코드", how="left")

    area_ha = result["상권_면적_m2"] / 10_000
    result["직장인구_밀도_명_ha"] = result["총_직장_인구_수"] / area_ha
    result["평일_일평균_매출_원"] = result["주중_매출_금액"] / 5
    result["주말_일평균_매출_원"] = result["주말_매출_금액"] / 2
    result["평일_주말_매출강도"] = (
        result["평일_일평균_매출_원"] / result["주말_일평균_매출_원"]
    )
    result["11_14시_매출비중"] = (
        result["시간대_11~14_매출_금액"] / result["당월_매출_금액"]
    )

    result["평일매출집중_통과"] = result["평일_주말_매출강도"] > 1
    result["오피스형_필터통과"] = result["평일매출집중_통과"]

    result["점포당_월평균_추정매출_원"] = (
        result["당월_매출_금액"] / 3 / result["점포_수"].replace(0, pd.NA)
    )
    return result.sort_values(
        ["오피스형_필터통과", "점포당_월평균_추정매출_원"],
        ascending=[False, False],
    )


def load_rone_rent_reference() -> pd.DataFrame:
    rent_files = sorted(RAW_ROOT.glob("rone_seoul_commercial_rent_*Q*.csv"))
    if not rent_files:
        return pd.DataFrame()
    return pd.read_csv(rent_files[-1], encoding="utf-8-sig")


def rank_candidates(office: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    candidates = office.copy()
    office_candidates = candidates[
        candidates["오피스형_필터통과"]
        & candidates["점포당_월평균_추정매출_원"].notna()
    ].copy()
    office_candidates = office_candidates.sort_values(
        ["점포당_월평균_추정매출_원", "당월_매출_금액"],
        ascending=False,
    )
    office_candidates["추천_순위"] = range(1, len(office_candidates) + 1)
    office_candidates["최종5개_선정"] = office_candidates["추천_순위"] <= 5

    candidates = candidates.merge(
        office_candidates[["상권_코드", "추천_순위", "최종5개_선정"]],
        on="상권_코드",
        how="left",
    )
    candidates["최종5개_선정"] = candidates["최종5개_선정"].fillna(False)
    top5 = office_candidates[office_candidates["최종5개_선정"]].copy()
    return candidates, top5


def build_quality_summary(
    semiindustrial: pd.DataFrame,
    office: pd.DataFrame,
    rent_reference: pd.DataFrame,
    top5: pd.DataFrame,
) -> pd.DataFrame:
    rows = [
        ("서울 전체 상권 수", len(semiindustrial), "상권유형 4종을 포함한 상권 경계 원본"),
        (
            "준공업지역 50% 이상 교차 상권 수",
            int(semiindustrial["준공업지역_필터통과"].sum()),
            "공간 교차 계산",
        ),
        (
            "오피스형 필터 통과 상권 수",
            int(office["오피스형_필터통과"].sum()),
            "평일/주말 일평균 커피·음료 매출강도 > 1",
        ),
        (
            "직장인구 기준분기",
            WORKPLACE_QUARTER,
            "서울시 상권분석서비스 직장인구-상권",
        ),
        (
            "추정매출·점포 기준분기",
            SALES_STORES_QUARTER,
            "서울시 상권분석서비스 추정매출·점포-상권",
        ),
        (
            "R-ONE 상대 임대료 부담 관측치 수",
            len(rent_reference),
            "소규모·중대형 상가의 지역별 환산 월 임대료 상대비교",
        ),
        ("외국인 지표 반영 전 매출 상위 후보 수", len(top5), "점포당 월평균 추정매출 내림차순"),
    ]
    return pd.DataFrame(rows, columns=["점검항목", "결과", "산출기준"])


def save_csv(df: pd.DataFrame, filename: str) -> None:
    df.to_csv(OUTPUT_DIR / filename, index=False, encoding="utf-8-sig")


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    extract_public_archives()
    semiindustrial = calculate_semiindustrial_overlap()
    office = classify_office_trade_areas(semiindustrial)
    rent_reference = load_rone_rent_reference()
    ranked, top5 = rank_candidates(office)
    quality = build_quality_summary(
        semiindustrial, office, rent_reference, top5
    )

    save_csv(
        semiindustrial,
        "01_seoul_semiindustrial_trade_areas.csv",
    )
    save_csv(office, "02_office_trade_area_filter.csv")
    if not rent_reference.empty:
        save_csv(rent_reference, "03_rone_seoul_commercial_rent_reference.csv")
    save_csv(ranked, "04_candidate_trade_areas_ranked.csv")
    save_csv(top5, "05_top5_candidate_trade_areas.csv")
    save_csv(quality, "06_data_quality_summary.csv")

    print(quality.to_string(index=False))
    if len(top5) < 5:
        print(
            f"\n주의: 합의된 필수 조건을 모두 적용하면 최종 후보는 "
            f"{len(top5)}개이므로 5개를 임의로 채우지 않았습니다."
        )


if __name__ == "__main__":
    main()
