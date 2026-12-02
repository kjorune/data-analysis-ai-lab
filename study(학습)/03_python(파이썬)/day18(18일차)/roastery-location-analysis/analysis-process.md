# 로스터리카페 상권 분석 과정

공개 원본에서 준공업지역과 겹치는 상권을 찾고, 매출과 점포 정보를 붙여 후보를 줄였습니다. 마지막 순위에는 외국인 유입을 보조 지표로 넣었습니다.

| 단계 | 중간 데이터와 결과 |
| --- | --- |
| 상권과 용도지역의 겹치는 면적 계산 | [상권별 교차비율](data/processed/01_seoul_semiindustrial_trade_areas.csv) |
| 같은 상권 코드에 직장인구·매출·점포 수 결합 | [평일 매출 기준을 적용할 표](data/processed/02_office_trade_area_filter.csv) · [가공 품질 확인](data/processed/06_data_quality_summary.csv) |
| 평일 매출이 강한 후보에서 매출 기준 순위 계산 | [외국인 지표를 넣기 전 순위](data/processed/04_candidate_trade_areas_ranked.csv) · [매출 기준 상위 5곳](data/processed/05_top5_candidate_trade_areas.csv) |
| 외국인 유입을 더해 순위 비교 | [상권별 유입 지표](data/processed/07_foreigner_inflow_index.csv) · [매출과 유입 점수를 합친 후보](data/processed/08_candidate_trade_areas_foreigner_scored.csv) · [상위 5곳](data/processed/09_top5_foreigner_adjusted.csv) |
| 후속 노트북에서 결측과 매출 보정 검토 | [결측 요약](results/eda_missing_summary.csv) · [매출 조건별 그룹 비교](results/eda_sales_group_summary.csv) · [가설 검토](results/roastery_hypothesis_results.csv) · [보정 후 상위 후보](results/roastery_top5_candidates.csv) |
| 결과 비교 | [가중치별 상위 후보](data/processed/kwon-weight-sensitivity-top5.csv) · [단계별 후보 수](data/processed/roastery_candidate_funnel.csv) · [최종 요약](README.md) |

매출과 외국인 유입을 처음 합친 순위는 `09_top5_foreigner_adjusted.csv`입니다. `roastery_top5_candidates.csv`는 이후 노트북에서 점포 수가 적을 때의 매출 변동을 보수적으로 반영한 표입니다. 후속 분석에서 문래역은 점포 자료를 더 확인할 대상으로 남기고 보정 순위에서 뺐습니다.

## 실행

상권 분석 폴더에서 실행합니다. [공개 자료 제공처](<data/README.md>)에서 원본 5개를 받아 `data/raw/`에 둡니다. 전처리 스크립트는 이 자료를 읽고 `artifacts/preprocessing/`에 새 CSV를 만듭니다. 노트북은 저장소에 함께 있는 `data/processed/`를 읽으므로 전처리를 다시 돌리지 않아도 열 수 있습니다.

```sh
python -m pip install -r requirements-analysis.txt
python scripts/prepare_trade_areas.py
jupyter notebook notebooks/01-eda.ipynb notebooks/02-location-scoring.ipynb
```

외국인 유입 지표를 다시 만드는 코드는 [유입 지표 가공 스크립트](scripts/build_foreign_visitor_index.py)에 있습니다. 이 단계에는 외국인 생활인구와 250m 격자 원본이 별도로 필요합니다. [공개 원본 목록](data/README.md) · [EDA 노트북](notebooks/01-eda.ipynb) · [입지 분석 노트북](notebooks/02-location-scoring.ipynb)
