# 분석서 만들기

시즌 메뉴를 고를 때는 자료마다 답할 수 있는 질문을 나눴습니다. 로스터리카페 이전 과제에서는 그 방식으로 상권을 거를 조건을 정하고, 서울 상권 1,650곳에서 먼저 방문할 5곳을 골랐습니다.

## 개인 과제

- [시즌 메뉴 기획서](<day02(2일차)/seasonal-menu-planning.md>)에서 단일 매장의 판매 기록과 메뉴별 검색 추이를 비교해 여름과 겨울에 먼저 시험할 메뉴를 골랐습니다.
- [로스터리 임장 후보 선정](<day06(6일차)/roastery-relocation-portfolio.md>)에서 2025년 4분기 커피·음료 추정매출로 평일 수요가 강한 상권 33곳을 추렸습니다. 매출과 외국인 유입의 비중을 바꿔도 상위 5곳에 남은 곳은 문래동주민센터, 가산디지털단지, 구로디지털단지였습니다.
- [Python 후속 분석](<../03_python(파이썬)/day18(18일차)/roastery-location-analysis/README.md>)에서는 점포가 적은 곳의 매출을 보정해 같은 자료로 순위를 다시 계산했습니다. 이 페이지에서 초기 지표 설계, 6일차 순위, 후속 순위를 비교할 수 있습니다.

## 강의 교안과 실습

새싹 은평 4기 분석 기획 수업에서 배운 내용을 개인 과제에 어떻게 적용했는지 정리했습니다. 1일차는 공개 데이터 후보를 준비하는 과제였고, 강의 슬라이드는 2일차부터 시작합니다.

| 일차별 기록 | 강의 주제 | 내 과제에서 확인한 내용 |
| --- | --- | --- |
| [1일차](<day01(1일차)/README.md>) | 공개 데이터 후보 준비 | [시즌 음료 기획서](<day02(2일차)/seasonal-menu-planning.md>)에서 서울 상권별 업종 매출과 한 매장의 메뉴 판매량을 구분했습니다. 업종 매출만으로는 어떤 음료가 팔렸는지 알 수 없었습니다. |
| [2일차](<day02(2일차)/README.md>) | 내 데이터에서 의사결정까지 | 한 매장이 판매한 시즌 음료 253잔 중 베리 에이드는 55잔, 레몬 에이드는 38잔이었습니다. [여름과 겨울 후보](<day02(2일차)/README.md>)는 매장 테스트를 거쳐야 합니다. |
| [3일차](<day03(3일차)/README.md>) | KPI와 핵심 성과지표 설계 | [로스터리 입지 지표](<day03(3일차)/roastery-relocation-metrics.md>)를 정할 때 평일 매출은 5로, 주말 매출은 2로 나눠 요일 수 차이를 줄였습니다. |
| [4일차](<day04(4일차)/README.md>) | 퍼널 분석과 사용자 행동 | [점주의 이전 과정](<day04(4일차)/customer-journey.md>)을 그렸습니다. 공개 자료에서 점주의 개별 행동을 추적할 수 없어, 조건별로 남는 상권 수를 셌습니다. |
| [5일차](<day05(5일차)/README.md>) | 문제 정의와 가설 검증 | [점심 매출 비중](<day05(5일차)/lunch-share-by-group.png>)의 중앙값은 평일 매출이 강한 33곳에서 43.63%, 나머지 19곳에서 32.03%였습니다. 두 집단을 나눈 기준과 점심 비중은 같은 매출 자료에서 계산했습니다. |
| [6일차](<day06(6일차)/README.md>) | 분석 기획서와 팀 발표 | [입지 기획서](<day06(6일차)/roastery-relocation-portfolio.md>)에서는 가중치를 여섯 가지로 바꿔도 상위 5곳에 계속 남은 세 상권부터 둘러보기로 했습니다. |

<details>
<summary><strong>수강생용 강의 교안 PDF 보기</strong> · 강의 저장소 접근 권한 필요</summary>

새싹 은평 4기 「데이터 기반 문제 정의 및 분석 기획」 강의 저장소에서 직접 열리는 링크입니다. 수강 계정으로 로그인해야 하며, 접근 권한이 없으면 GitHub에서 404 화면이 뜹니다.

- [2일차 · 내 데이터에서 의사결정까지](https://github.com/james-joobs/eunpyeong4-data-analysis-planning/blob/main/lessons/day02/slides.pdf)
- [3일차 · KPI와 핵심 성과지표 설계](https://github.com/james-joobs/eunpyeong4-data-analysis-planning/blob/main/lessons/day03/slides.pdf)
- [4일차 · 퍼널 분석과 사용자 행동](https://github.com/james-joobs/eunpyeong4-data-analysis-planning/blob/main/lessons/day04/slides.pdf)
- [5일차 · 문제 정의와 가설 검증](https://github.com/james-joobs/eunpyeong4-data-analysis-planning/blob/main/lessons/day05/slides.pdf)
- [6일차 · 분석 기획서와 팀 발표](https://github.com/james-joobs/eunpyeong4-data-analysis-planning/blob/main/lessons/day06/slides.pdf)

</details>

## 최종 결과물과 배운 점

[시즌 메뉴 기획서](<day02(2일차)/seasonal-menu-planning.md>)에서는 여름에 베리 시트러스 에이드, 겨울에 고구마 스파이스 라떼를 시험해 보자고 제안했습니다. 판매량은 한 매장에서 실제로 팔린 잔 수이고 검색 추이는 상대적인 관심도입니다. 둘을 한 점수로 합치지 않고 각 메뉴를 시험해 볼 근거로 나눠 썼습니다.

[로스터리 이전 기획서](<day06(6일차)/roastery-relocation-portfolio.md>)에서 3위였던 문래역은 [18일차 재검토](<../03_python(파이썬)/day18(18일차)/roastery-location-analysis/README.md>)에서 보류했습니다. 점포당 매출을 볼 때는 그 값을 계산한 점포 수까지 봐야 했습니다.

[전체 학습 기록](../README.md) · [첫 화면](../../README.md)
