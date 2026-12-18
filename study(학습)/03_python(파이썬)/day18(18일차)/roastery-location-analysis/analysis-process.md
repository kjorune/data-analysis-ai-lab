# 로스터리카페 상권 분석 과정

공개 원본에서 준공업지역과 겹치는 상권을 찾고, 매출과 점포 정보를 붙여 후보를 줄였습니다. 마지막 순위에는 외국인 유입을 보조 지표로 넣었습니다.

| 단계 | 중간 데이터와 결과 |
| --- | --- |
| 상권과 용도지역의 겹치는 면적 계산 | [상권별 교차비율](data/processed/01_seoul_semiindustrial_trade_areas.csv) |
| 같은 상권 코드에 직장인구·매출·점포 수 결합 | [평일 매출 기준을 적용할 표](data/processed/02_office_trade_area_filter.csv) · [가공 품질 확인](data/processed/06_data_quality_summary.csv) |
| 평일 매출이 강한 후보에서 매출 기준 순위 계산 | [외국인 지표를 넣기 전 순위](data/processed/04_candidate_trade_areas_ranked.csv) · [매출 기준 상위 5곳](data/processed/05_top5_candidate_trade_areas.csv) |
| 외국인 유입을 더해 순위 비교 | [상권별 유입 지표](data/processed/07_foreigner_inflow_index.csv) · [매출과 유입 점수를 합친 후보](data/processed/08_candidate_trade_areas_foreigner_scored.csv) · [상위 5곳](data/processed/09_top5_foreigner_adjusted.csv) |
| 후속 노트북에서 결측과 매출 보정 검토 | [결측 요약](results/eda_missing_summary.csv) · [매출 조건별 그룹 비교](results/eda_sales_group_summary.csv) · [가설 검토](results/roastery_hypothesis_results.csv) · [보정 후 상위 후보](results/roastery_top5_candidates.csv) |
| 결과 비교 | [6일차 가중치별 상위 후보](data/processed/kwon-weight-sensitivity-top5.csv) · [6일차 단계별 후보 수](data/processed/roastery_candidate_funnel.csv) · [18일차 가중치 비교와 순위](notebooks/02-location-scoring.ipynb) · [판본별 순위 요약](README.md) |

매출과 외국인 유입을 처음 합친 순위는 `09_top5_foreigner_adjusted.csv`입니다. `roastery_top5_candidates.csv`는 이후 노트북에서 점포 수가 적을 때의 매출 변동을 보수적으로 반영한 표입니다. 후속 분석에서 문래역은 점포 자료를 더 확인할 대상으로 남기고 보정 순위에서 뺐습니다.

## 실행

[필요한 패키지](requirements-analysis.txt)를 설치하면 노트북 두 개가 공개본에 있는 `data/processed/`를 읽습니다. 이 문서가 있는 상권 분석 폴더에서 아래 명령을 실행한 뒤, 탐색 노트북과 후보 선정 노트북을 차례로 엽니다. 두 노트북을 다시 실행하면 표와 그림이 `artifacts/` 아래에 저장됩니다.

```sh
python -m pip install -r requirements-analysis.txt
jupyter notebook
```

[상권 전처리 코드](scripts/prepare_trade_areas.py)로 원본부터 다시 가공하려면 [공개 자료 목록](data/README.md)에 적힌 원본 5개를 `data/raw/`에 둔 뒤 `python scripts/prepare_trade_areas.py`를 실행합니다. [외국인 유입 지표](scripts/build_foreign_visitor_index.py)까지 다시 만들려면 같은 곳에 외국인 생활인구 `250_FORN_TEMP_202606.zip`과 250m 격자 `seoul_250m_grid.zip`을 추가한 뒤 `python scripts/build_foreign_visitor_index.py`를 실행합니다. 두 스크립트가 새로 만든 CSV는 `artifacts/preprocessing/`에 저장됩니다.

[탐색 노트북](notebooks/01-eda.ipynb) · [후보 선정 노트북](notebooks/02-location-scoring.ipynb)
