# 호텔 검색 분석 과정

팀은 처음에 검색 방법과 조건 변경이 탐색 성과에 미치는 영향을 보고자 했다. 2026년 8월 28~31일에 과제 참여자 41명이 남긴 검색 세션 43개와 검색 296건에서, 결과 0건 뒤 같은 세션에서 바로 다음 검색이 이어졌는지와 결과가 나왔는지를 셌다. 팀장이 관측 비율을 출발점으로 합성 사용자 10,000명의 검색 흐름을 만들었고, 두 분석에서 검색 0건률과 즉시 회복률의 분모를 같은 방식으로 정의했다.

| 단계 | 중간 데이터와 결과 |
| --- | --- |
| 검색 흐름 집계 | 같은 세션의 0건 검색과 바로 다음 검색을 짝지어 재검색 140건과 즉시 회복 24건을 셌다. [관측 지표와 분자·분모](data/processed/baseline-metrics.csv) · [31일차 SQL 검토](<appendix(부록)/day31(31일차)/hotel-zero-result-recovery.md>) |
| 합성 시나리오 입력 정의 | [확률 파라미터](data/processed/generation-parameters.csv) |
| 합성 DB 생성 후 구조 확인 | [테이블별 행 수](data/processed/enlarged-table-counts.csv) |
| 대조군·실험군의 검색 흐름 비교 | [분자·분모별 결과](results/metric_results.csv) · [검색 상태 전이](results/transition_counts.csv) · [구간별 결과](results/segment_results.csv) |
| 합성 조건 안에서의 결과 변동 확인 | 실험군과 대조군의 지표 차이를 퍼센트포인트로 비교했다. [합성 조건별 지표 차이와 구간](results/metric_bootstrap_ci.csv) |

[검산 노트북](notebooks/01-metrics-from-aggregates.ipynb)은 공개 집계표에서 분자와 분모를 읽어 비율을 다시 계산한다. 실험군은 지역 변경과 회복 확률 가정을 함께 바꿨으므로 각 조건의 효과는 구분할 수 없다. [발표 12장과 16장](presentation/README.md)
