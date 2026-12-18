# 로스터리카페 상권 추출 SQL 메모

후보 상권을 골라낸 기준을 PostgreSQL과 PostGIS 쿼리로 정리했습니다. 공간 계산 코드는 AI가 작성했습니다. 아래 쿼리를 실행하려면 원본 자료를 먼저 각 쿼리에 적힌 테이블과 열 이름으로 불러와야 합니다. [공개 결과표와 Python 가공 코드](<../../03_python(파이썬)/day18(18일차)/roastery-location-analysis/analysis-process.md>)

## 1. 준공업지역 교차비율 50% 이상 상권 추출

```sql
-- PostgreSQL + PostGIS
CREATE OR REPLACE VIEW semiindustrial_trade_areas AS
WITH trade_areas AS (
    SELECT
        "상권_코드",
        "상권_코드_명",
        "상권_유형_코드",
        "상권_유형",
        "자치구",
        "행정동",
        ST_Transform(ST_MakeValid(geom), 5186) AS geom
    FROM seoul_trade_area_boundaries
),
semiindustrial AS (
    SELECT
        ST_UnaryUnion(
            ST_Collect(ST_Transform(ST_MakeValid(geom), 5186))
        ) AS geom
    FROM seoul_zoning_areas
    WHERE "용도지역명" = '준공업지역'
),
overlap_result AS (
    SELECT
        t."상권_코드",
        t."상권_코드_명",
        t."상권_유형_코드",
        t."상권_유형",
        t."자치구",
        t."행정동",
        ST_Area(t.geom) AS "상권_면적_m2",
        ST_Area(ST_Intersection(t.geom, s.geom))
            AS "준공업지역_교차면적_m2",
        ST_Area(ST_Intersection(t.geom, s.geom))
            / NULLIF(ST_Area(t.geom), 0)
            AS "준공업지역_교차비율",
        t.geom
    FROM trade_areas AS t
    CROSS JOIN semiindustrial AS s
)
SELECT
    *,
    ("준공업지역_교차비율" >= 0.5) AS "준공업지역_필터통과"
FROM overlap_result;

SELECT *
FROM semiindustrial_trade_areas
WHERE "준공업지역_교차비율" >= 0.5
ORDER BY "준공업지역_교차비율" DESC;
```

## 2. 직장인구·커피 매출·점포 데이터 추출

```sql
CREATE OR REPLACE VIEW office_trade_area_candidates AS
WITH workplace AS (
    SELECT
        "상권_코드",
        "총_직장_인구_수"
    FROM seoul_trade_area_workplace_population
    WHERE "기준_년분기_코드" = 20261
),
sales AS (
    SELECT
        "상권_코드",
        "당월_매출_금액",
        "주중_매출_금액",
        "주말_매출_금액",
        "시간대_11~14_매출_금액"
    FROM seoul_trade_area_estimated_sales
    WHERE "기준_년분기_코드" = 20254
      AND "서비스_업종_코드_명" = '커피-음료'
),
stores AS (
    SELECT
        "상권_코드",
        "점포_수",
        "유사_업종_점포_수"
    FROM seoul_trade_area_stores
    WHERE "기준_년분기_코드" = 20254
      AND "서비스_업종_코드_명" = '커피-음료'
),
joined AS (
    SELECT
        t.*,
        w."총_직장_인구_수",
        s."당월_매출_금액",
        s."주중_매출_금액",
        s."주말_매출_금액",
        s."시간대_11~14_매출_금액",
        st."점포_수",
        st."유사_업종_점포_수"
    FROM semiindustrial_trade_areas AS t
    LEFT JOIN workplace AS w
        ON t."상권_코드" = w."상권_코드"
    LEFT JOIN sales AS s
        ON t."상권_코드" = s."상권_코드"
    LEFT JOIN stores AS st
        ON t."상권_코드" = st."상권_코드"
    WHERE t."준공업지역_교차비율" >= 0.5
),
metrics AS (
    SELECT
        *,
        "총_직장_인구_수"
            / NULLIF("상권_면적_m2" / 10000.0, 0)
            AS "직장인구_밀도_명_ha",
        "주중_매출_금액" / 5.0
            AS "평일_일평균_매출_원",
        "주말_매출_금액" / 2.0
            AS "주말_일평균_매출_원",
        ("주중_매출_금액" / 5.0)
            / NULLIF("주말_매출_금액" / 2.0, 0)
            AS "평일_주말_매출강도",
        "시간대_11~14_매출_금액"::numeric
            / NULLIF("당월_매출_금액", 0)
            AS "11_14시_매출비중",
        "당월_매출_금액" / 3.0
            / NULLIF("점포_수", 0)
            AS "점포당_월평균_추정매출_원"
    FROM joined
)
SELECT
    *,
    ("평일_주말_매출강도" > 1) AS "평일매출집중_통과",
    ("평일_주말_매출강도" > 1) AS "오피스형_필터통과"
FROM metrics;

SELECT *
FROM office_trade_area_candidates
WHERE "평일_주말_매출강도" IS NOT NULL
ORDER BY
    "오피스형_필터통과" DESC,
    "점포당_월평균_추정매출_원" DESC;
```

## 3. 2026년 6월 평일 11~14시 외국인 생활인구 추출

```sql
CREATE OR REPLACE VIEW weekday_lunch_foreigner_by_grid AS
WITH grid_hour AS (
    SELECT
        "일자"::date AS "일자",
        "시간",
        "250M격자",
        SUM(COALESCE("생활인구합계", 0)) AS "생활인구합계"
    FROM seoul_short_term_foreigner_population
    WHERE "일자"::date BETWEEN DATE '2026-06-01' AND DATE '2026-06-30'
      AND EXTRACT(ISODOW FROM "일자"::date) BETWEEN 1 AND 5
      AND "시간" IN (11, 12, 13, 14)
    GROUP BY
        "일자"::date,
        "시간",
        "250M격자"
)
SELECT
    "250M격자",
    AVG("생활인구합계") AS "평일_11_14시_단기체류외국인_평균",
    COUNT(*) AS "관측수"
FROM grid_hour
GROUP BY "250M격자";
```

## 4. 외국인 생활인구를 상권 단위로 공간 결합

```sql
CREATE OR REPLACE VIEW candidate_trade_areas_foreigner AS
WITH grids AS (
    SELECT
        g."250M격자",
        ST_Transform(ST_MakeValid(g.geom), 5186) AS geom,
        f."평일_11_14시_단기체류외국인_평균"
    FROM seoul_250m_grid AS g
    JOIN weekday_lunch_foreigner_by_grid AS f
      ON g."250M격자" = f."250M격자"
),
foreigner_by_trade_area AS (
    SELECT
        t."상권_코드",
        COUNT(*) AS "교차_250m격자수",
        SUM(
            g."평일_11_14시_단기체류외국인_평균"
            * ST_Area(ST_Intersection(t.geom, g.geom))
            / NULLIF(ST_Area(g.geom), 0)
        ) AS "평일_11_14시_단기체류외국인_추정"
    FROM office_trade_area_candidates AS t
    JOIN grids AS g
      ON ST_Intersects(t.geom, g.geom)
     AND ST_Area(ST_Intersection(t.geom, g.geom)) > 0
    WHERE t."오피스형_필터통과" = TRUE
    GROUP BY t."상권_코드"
)
SELECT
    t.*,
    f."교차_250m격자수",
    f."평일_11_14시_단기체류외국인_추정",
    f."평일_11_14시_단기체류외국인_추정"
        / NULLIF(t."상권_면적_m2" / 10000.0, 0)
        AS "평일_11_14시_단기체류외국인_밀도_명_ha"
FROM office_trade_area_candidates AS t
LEFT JOIN foreigner_by_trade_area AS f
  ON t."상권_코드" = f."상권_코드"
WHERE t."오피스형_필터통과" = TRUE;
```

## 5. 매출점수·외국인 유입지수·종합점수 계산

```sql
CREATE OR REPLACE VIEW final_candidate_ranking AS
WITH candidates AS (
    SELECT *
    FROM candidate_trade_areas_foreigner
    WHERE "점포당_월평균_추정매출_원" IS NOT NULL
      AND "평일_11_14시_단기체류외국인_밀도_명_ha" IS NOT NULL
),
rank_data AS (
    SELECT
        *,
        RANK() OVER (
            ORDER BY "점포당_월평균_추정매출_원"
        ) AS sales_rank_min,
        COUNT(*) OVER (
            PARTITION BY "점포당_월평균_추정매출_원"
        ) AS sales_tie_count,
        RANK() OVER (
            ORDER BY "평일_11_14시_단기체류외국인_밀도_명_ha"
        ) AS foreigner_rank_min,
        COUNT(*) OVER (
            PARTITION BY "평일_11_14시_단기체류외국인_밀도_명_ha"
        ) AS foreigner_tie_count,
        COUNT(*) OVER () AS candidate_count
    FROM candidates
),
scores AS (
    SELECT
        *,
        (
            sales_rank_min + (sales_tie_count - 1) / 2.0 - 1
        ) / NULLIF(candidate_count - 1, 0) * 100
            AS "매출점수_0_100",
        (
            foreigner_rank_min + (foreigner_tie_count - 1) / 2.0 - 1
        ) / NULLIF(candidate_count - 1, 0) * 100
            AS "외국인유입지수_0_100"
    FROM rank_data
),
composite_scores AS (
    SELECT
        *,
        "매출점수_0_100" * 0.8
            + "외국인유입지수_0_100" * 0.2
            AS "종합점수_0_100"
    FROM scores
),
ranked AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            ORDER BY
                "종합점수_0_100" DESC,
                "점포당_월평균_추정매출_원" DESC
        ) AS "외국인지표_반영_추천순위"
    FROM composite_scores
)
SELECT
    *,
    ("외국인지표_반영_추천순위" <= 5)
        AS "외국인지표_반영_최종5개"
FROM ranked;

SELECT
    "외국인지표_반영_추천순위" AS "순위",
    "상권_코드",
    "상권_코드_명",
    "상권_유형",
    "자치구",
    "점포당_월평균_추정매출_원",
    "평일_11_14시_단기체류외국인_밀도_명_ha",
    "매출점수_0_100",
    "외국인유입지수_0_100",
    "종합점수_0_100"
FROM final_candidate_ranking
WHERE "외국인지표_반영_추천순위" <= 5
ORDER BY "외국인지표_반영_추천순위";
```

## 6. R-ONE 서울 상가 임대료 추출

```sql
SELECT
    "상가유형",
    "수집일",
    "출처_URL",
    "CLS_ID",
    "CLS_FULLNM",
    "WRTTIME_IDTFR_ID",
    "WRTTIME_DESC",
    "DTA_VAL" AS "임대료_천원_m2",
    "DTA_VAL" * 3.3 AS "임대료_천원_평당",
    "DTA_VAL" * 3.3 / 10.0 AS "임대료_만원_평당"
FROM rone_commercial_rent
WHERE "WRTTIME_IDTFR_ID" = '202601'
  AND "STATBL_ID" IN (
      'T248223134698125',
      'T244363134858603'
  )
  AND "CLS_FULLNM" LIKE '서울%'
ORDER BY
    "상가유형",
    "CLS_ID";
```
