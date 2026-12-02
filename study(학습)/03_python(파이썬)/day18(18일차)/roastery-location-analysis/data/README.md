# 로스터리카페 상권 분석 데이터

원본은 서울 열린데이터광장에서 내려받을 수 있습니다. 전처리를 다시 실행할 경우 아래 파일명으로 `data/raw/`에 둡니다.

| 자료 | 사용한 기간·범위 | 재실행할 때 쓸 파일명과 출처 |
| --- | --- | --- |
| 상권 추정매출 | 2025년 파일 중 4분기 커피·음료 업종 | `seoul_trade_area_sales_2025.zip` · [서울 열린데이터광장](https://data.seoul.go.kr/dataList/OA-15572/S/1/datasetView.do) |
| 상권 점포 | 2025년 파일 중 4분기 커피·음료 업종 | `seoul_trade_area_stores_2025.zip` · [서울 열린데이터광장](https://data.seoul.go.kr/dataList/OA-15577/A/1/datasetView.do) |
| 상권 경계 | 서울 상권 1,650곳의 경계 | `seoul_trade_area_boundaries.zip` · [서울 열린데이터광장](https://data.seoul.go.kr/dataList/OA-15560/S/1/datasetView.do) |
| 직장인구 | 2026년 1분기 | `seoul_trade_area_workplace_population_2026Q1.csv` · [서울 열린데이터광장](https://data.seoul.go.kr/dataList/OA-15569/S/1/datasetView.do) |
| 도시 용도지역 | 2026년 2월 | `seoul_urban_zoning_202602.zip` · [서울 열린데이터광장](https://data.seoul.go.kr/dataList/OA-21136/S/1/datasetView.do) |

단기체류 외국인 생활인구는 2026년 6월 평일 점심시간 자료로 상권별 유입 지표를 만들었습니다. 저장소에는 상권별 가공 지표와 제공처를 연결했습니다. 출처는 서울특별시·KT, 서울시 통신데이터입니다. [상권별 가공 지표](processed/07_foreigner_inflow_index.csv) · [생활인구 원본 제공처](https://data.seoul.go.kr/dataList/OA-22786/S/1/datasetView.do)

원본과 가공 CSV가 분석에서 어떻게 이어지는지는 [분석 과정](../analysis-process.md)에서 확인할 수 있습니다.
