# 새싹 팀 프로젝트

## 최종 결과물과 배운 점

| 프로젝트 | 최종 결과물 | 분석하면서 배운 점 |
| --- | --- | --- |
| [일본 호텔 검색](<01_hotel-search(호텔검색_미니프로젝트)/README.md>) | [검색 회복 퍼널](<01_hotel-search(호텔검색_미니프로젝트)/results/search-recovery-funnel.png>) · [최종 발표 발췌 5장](<01_hotel-search(호텔검색_미니프로젝트)/presentation/README.md>) | 같은 회복 24건을 전체 0건 검색 147건으로 나누면 16.3%, 재검색 140건으로 나누면 17.1%다. 어떤 행동을 설명할지에 따라 분모를 골랐다. |
| [테이렌 1차 · SIEM봤다](<02_siem-email(SIEM봤다_테이렌1차)/README.md>) | [두 모델의 비교표](<02_siem-email(SIEM봤다_테이렌1차)/presentation/slides/slide-16.jpg>) · [최종 발표 발췌 6장](<02_siem-email(SIEM봤다_테이렌1차)/presentation/README.md>) | 한 사용자가 여러 날 경보를 받을 수 있다. 조사에 필요한 경보 건수와 사건 기간에 찾은 사람 수를 나눠야 모델을 비교할 수 있었다. |
| [테이렌 2차 · TEIREN SIEM](<03_teiren-siem(테이렌2차)/README.md>) | [세션별 탐지 결과](<03_teiren-siem(테이렌2차)/presentation/slides/slide-21.jpg>) · [최종 발표 발췌 5장](<03_teiren-siem(테이렌2차)/presentation/README.md>) | 같은 서버와 시각만으로는 한 사람의 행동이라고 단정할 수 없었다. 로그 식별자로 확인한 연결과 추정한 연결을 구분했다. |

## 분석 과정과 검산

| 프로젝트 | 계산 근거 | 일차별 기록 |
| --- | --- | --- |
| 호텔 검색 | [관측 자료와 합성 실험](<01_hotel-search(호텔검색_미니프로젝트)/analysis-process.md>) · [회복률 노트북](<01_hotel-search(호텔검색_미니프로젝트)/notebooks/01-metrics-from-aggregates.ipynb>) | [26~37일차](<01_hotel-search(호텔검색_미니프로젝트)/appendix(부록)/README.md>) |
| 테이렌 1차 | [같은 경보량에서 비교한 결과](<02_siem-email(SIEM봤다_테이렌1차)/analysis-process.md>) · [기준선 노트북](<02_siem-email(SIEM봤다_테이렌1차)/notebooks/01-baseline-and-alert-review.ipynb>) | [39~49일차](<02_siem-email(SIEM봤다_테이렌1차)/appendix(부록)/README.md>) |
| 테이렌 2차 | [로그 통합과 위험점수](<03_teiren-siem(테이렌2차)/analysis-process.md>) · [점수 검산 노트북](<03_teiren-siem(테이렌2차)/notebooks/01-stage-and-risk-check.ipynb>) | [48~58일차](<03_teiren-siem(테이렌2차)/appendix(부록)/README.md>) |

38일차는 날짜와 작업을 확인할 기록을 찾지 못했다. 48~49일차에는 테이렌 1차 최종 발표와 2차 프로젝트 착수가 겹쳤다.

[프로젝트 원본 저장소](../docs/original-repositories.md) · [학습 기록](<../study(학습)/README.md>) · [첫 화면](../README.md)
