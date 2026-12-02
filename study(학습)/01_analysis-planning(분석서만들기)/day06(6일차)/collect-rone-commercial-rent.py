from __future__ import annotations

import json
import os
from datetime import datetime
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

import pandas as pd


PROJECT_ROOT = (Path(__file__).resolve().parent / "../../03_python(파이썬)/day18(18일차)/roastery-location-analysis").resolve()
RAW_ROOT = PROJECT_ROOT / "data" / "raw"

API_ENDPOINT = "https://www.reb.or.kr/r-one/openapi/SttsApiTblData.do"
SOURCE_URL = "https://www.reb.or.kr/r-one/portal/openapi/openApiIntroPage.do"
TABLES = {
    "소규모 상가": "T248223134698125",
    "중대형 상가": "T244363134858603",
}


def request_table(api_key: str, table_id: str, period: str) -> list[dict]:
    params = {
        "KEY": api_key,
        "Type": "json",
        "pIndex": 1,
        "pSize": 1000,
        "STATBL_ID": table_id,
        "DTACYCLE_CD": "QY",
        "WRTTIME_IDTFR_ID": period,
    }
    with urlopen(API_ENDPOINT + "?" + urlencode(params), timeout=30) as response:
        payload = json.load(response)

    if "SttsApiTblData" not in payload:
        return []

    blocks = payload["SttsApiTblData"]
    result = blocks[0]["head"][1]["RESULT"]
    if result["CODE"] != "INFO-000":
        raise RuntimeError(f"R-ONE API 오류: {result['CODE']} {result['MESSAGE']}")
    return blocks[1].get("row", [])


def find_latest_period(api_key: str) -> str:
    current_year = datetime.now().year
    table_id = next(iter(TABLES.values()))
    for year in range(current_year, current_year - 3, -1):
        for quarter in range(4, 0, -1):
            period = f"{year}{quarter:02d}"
            if request_table(api_key, table_id, period):
                return period
    raise RuntimeError("최근 3년 안에서 조회 가능한 분기 데이터를 찾지 못했습니다.")


def collect_seoul_rent(api_key: str, period: str) -> pd.DataFrame:
    frames = []
    for property_type, table_id in TABLES.items():
        rows = request_table(api_key, table_id, period)
        frame = pd.DataFrame(rows)
        frame = frame[
            frame["CLS_FULLNM"].fillna("").str.startswith("서울")
        ].copy()
        frame.insert(0, "상가유형", property_type)
        frame.insert(1, "수집일", datetime.now().date().isoformat())
        frame.insert(2, "출처_URL", SOURCE_URL)
        frame["임대료_천원_평당"] = frame["DTA_VAL"] * 3.3
        frame["임대료_만원_평당"] = frame["임대료_천원_평당"] / 10
        frames.append(frame)

    result = pd.concat(frames, ignore_index=True)
    return result.sort_values(["상가유형", "CLS_ID"]).reset_index(drop=True)


def main() -> None:
    api_key = os.environ.get("RONE_API_KEY")
    if not api_key:
        raise RuntimeError(
            "RONE_API_KEY 환경변수가 없습니다. 새 터미널이나 Codex를 다시 시작한 뒤 실행하세요."
        )

    period = find_latest_period(api_key)
    dataset = collect_seoul_rent(api_key, period)

    RAW_ROOT.mkdir(parents=True, exist_ok=True)
    quarter = int(period[-2:])
    output_path = (
        RAW_ROOT
        / f"rone_seoul_commercial_rent_{period[:4]}Q{quarter}.csv"
    )
    dataset.to_csv(output_path, index=False, encoding="utf-8-sig")

    print(f"저장: {output_path}")
    print(f"기준: {dataset['WRTTIME_DESC'].iloc[0]}")
    print(f"서울 관측치: {len(dataset)}행")
    print(dataset.groupby("상가유형").size().to_string())


if __name__ == "__main__":
    main()
