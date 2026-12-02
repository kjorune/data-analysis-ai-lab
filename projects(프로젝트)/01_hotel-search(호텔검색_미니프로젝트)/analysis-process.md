# 호텔 검색 합성 분석 과정

관측 검색 기록에서 확인한 비율을 합성 데이터의 생성 기준으로 썼습니다. 생성 후 행 수와 지표의 분자·분모를 기록해, 결과가 어떤 입력과 규칙에서 나왔는지 확인할 수 있게 했습니다.

| 단계 | 중간 데이터와 결과 |
| --- | --- |
| 관측 기록에서 생성 기준 계산 | [관측 지표와 분자·분모](data/processed/baseline-metrics.csv) |
| 합성 시나리오 입력 정의 | [확률 파라미터](data/processed/generation-parameters.csv) |
| 합성 DB 생성 후 구조 확인 | [테이블별 행 수](data/processed/enlarged-table-counts.csv) |
| 대조군·실험군의 검색 흐름 비교 | [분자·분모별 결과](results/metric_results.csv) · [검색 상태 전이](results/transition_counts.csv) · [구간별 결과](results/segment_results.csv) |
| 합성 모형 안에서의 결과 변동 확인 | [조건부 구간](results/metric_bootstrap_ci.csv) |

[공개용 주피터 노트북](notebooks/01-metrics-from-aggregates.ipynb)은 기존 분석 노트북의 지표 검산을 공개 집계표로 따라 합니다. 행 단위 분석에 사용한 합성 DB는 이 저장소에 포함하지 않았습니다. 군 간 차이는 실제 사용자에게서 관측한 효과가 아닌 생성 규칙의 결과입니다.
