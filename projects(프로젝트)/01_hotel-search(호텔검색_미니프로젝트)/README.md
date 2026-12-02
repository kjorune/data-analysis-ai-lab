# 호텔 검색 1만 명 합성 시뮬레이션

호텔 검색 팀 프로젝트에서 합성 사용자 **10,000명**의 검색 흐름을 만들어, 검색 0건률과 다음 검색에서 결과가 나오는 비율을 살펴봤습니다.

| 지표 | 대조군 | 실험군 |
| --- | ---: | ---: |
| 검색 0건률 | 49.93% | 43.59% |
| 즉시 회복률 | 16.90% | 22.02% |

검색 0건률의 분모는 전체 검색입니다. 즉시 회복률은 0건 검색 뒤에 후속 검색이 있는 경우 중 바로 다음 검색에서 결과가 나온 비율입니다. 실험군은 지역 변경과 더 높은 회복 확률을 생성 규칙에 넣어 만들었습니다. 표의 차이는 그 가정이 지표에 반영된 값입니다.

[지표별 분자·분모](results/metric_results.csv) · [검색 상태 전이](results/transition_counts.csv) · [구간별 집계](results/segment_results.csv)

[중간 데이터와 주피터 노트북](analysis-process.md)

[발표 슬라이드 이미지](presentation/README.md) · [팀 원본 저장소](https://github.com/ji0ung/sesac-data-analysis-mini-project)
