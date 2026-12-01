# TEIREN SIEM 분석 과정

제공받은 로그 4종의 시각과 계정 표기를 맞춘 뒤 통합 타임라인을 만들었습니다. 세션을 연결하고 탐지 신호를 계산한 뒤 어떤 세션부터 조사할지 정했습니다.

| 단계 | 공개한 중간 데이터와 결과 |
| --- | --- |
| 로그 4종 정규화 및 통합 타임라인 생성 | [로그별 행 수와 통합 후 행 수](data/processed/stage-counts.csv) |
| 업무 세션 구성 | [세션 유형별 건수](data/processed/session-types.csv) |
| 탐지 신호를 세션에 귀속하고 점수 합산 | [위험점수 구간별 세션 수](results/risk-score-distribution.csv) |
| 기준점수와 연결 신뢰도를 바꿔 결과 비교 | [가중치 민감도 집계](results/risk-sensitivity.csv) |
| 경보 세션의 판정 근거 검토 | [최종 결과](README.md) |

위 파일은 프로젝트에 저장된 단계별 결과에서 계정·IP·개별 세션 식별값을 제외하고 집계한 자료입니다. [검산 노트북](notebooks/01-stage-and-risk-check.ipynb)에서 실제 행 수와 세션 수를 대조합니다. 점수 계산 셀은 [가상 입력](data/demo-signals.csv)을 사용합니다.
