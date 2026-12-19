# 파이썬

반려견 돌보기 절차를 함수로 나눈 뒤, 리스트와 딕셔너리로 준비물과 행동을 묶고 클래스로 하네스 착용 여부나 배고픔 같은 상태를 표현했습니다. 이후에는 주문 데이터를 정제하고, 와인 분류 모델을 비교하고, 앞서 기획한 로스터리카페 입지 분석을 Python으로 다시 살폈습니다.

## 개인 실습

- [반려견 돌보기](<day15(15일차)/pet-care-classes.py>)를 실행하면 주인과 반려견의 행동이 아침 일과 순서대로 나옵니다. [14일차 함수 버전](<day14(14일차)/pet-care.py>)과 비교해 행동과 상태가 코드에서 어디에 있는지 볼 수 있습니다.
- [주문 데이터 정제](<day16(16일차)/data-cleaning.md>)에서 주문 상품 2,012행을 1,978행으로 줄였습니다. 결측 단가를 채우는 기준에 따라 할인 전 매출 합계가 2,327,650원 달라졌습니다.
- [와인 특성 선택](<day17(17일차)/wine-classification/README.md>)에서 처음 정한 네 가지 특성으로 분류한 실습과 학습 데이터에서 네 가지를 고른 후속 실습의 점수와 코드를 함께 볼 수 있습니다.
- [로스터리카페 이전 후보 재검토](<day18(18일차)/roastery-location-analysis/README.md>)에서 점포가 적고 극단적인 매출을 기록한 문래역을 현장 확인 대상으로 보류했습니다. 남은 32곳의 매출을 보정해 상위 5곳을 다시 골랐습니다.

## 강의 교안과 실습

새싹 은평 4기 Python 교안의 1~6차시는 전체 과정의 13~18일차입니다. 수업에서 다룬 주제와 제 실습 순서가 조금 달랐습니다. 와인 분류는 17일차 기록에 있고, 18일차에는 상권 후보를 다시 계산했습니다.

| 일차별 기록 | 강의 주제 | 내 과제에서 확인한 내용 |
| --- | --- | --- |
| [13일차](<day13(13일차)/README.md>) | Python과 첫 프로그램 | [반려견의 하루](<day13(13일차)/pet-care-routine-plan.md>)를 사람과 반려견의 행동으로 나눴습니다. 준비물처럼 차례로 꺼낼 값과 반복할 행동을 구분했습니다. |
| [14일차](<day14(14일차)/README.md>) | 조건과 반복 | [산책 함수](<day14(14일차)/pet-care.py>)에서 냄새를 맡거나 마킹할 때만 기다리도록 했습니다. 두 행동을 목록에 넣고 현재 행동이 목록에 있는지 검사했습니다. |
| [15일차](<day15(15일차)/README.md>) | 함수와 CSV | 함수가 돌려주는 값과 화면에 출력하는 값을 구분했습니다. [클래스 실습](<day15(15일차)/pet-care-classes.py>)에서는 하네스 착용 여부를 반려견의 상태로 저장했습니다. |
| [16일차](<day16(16일차)/README.md>) | pandas로 데이터 다루기 | [주문 상품 2,012행](<day16(16일차)/data-cleaning.md>)에서 중복과 범위를 벗어난 값을 정리해 1,978행을 남겼습니다. 단가를 어떤 집단의 중앙값으로 채웠는지에 따라 매출 합계가 바뀌었습니다. |
| [17일차](<day17(17일차)/README.md>) | 집계 분석과 데이터 시각화 | [와인 분류 노트북](<day17(17일차)/day-17-wine-baseline.ipynb>)에서 품종별로 맞힌 개수와 틀린 개수를 혼동행렬로 확인했습니다. |
| [18일차](<day18(18일차)/README.md>) | 머신러닝 기초와 분석 보고 | [와인 특성 선택](<day17(17일차)/wine-classification/feature-selection.ipynb>)에서 학습 자료와 시험 자료를 구분했습니다. [상권 분석](<day18(18일차)/roastery-location-analysis/README.md>)에서는 가중치를 바꿔도 후보에 계속 남는 지역을 찾았습니다. |

<details>
<summary><strong>수강생용 강의 교안 PDF 보기</strong> · 강의 저장소 접근 권한 필요</summary>

새싹 은평 4기 「Python 첫걸음에서 데이터 분석까지」 강의 저장소에서 직접 열리는 링크입니다. 수강 계정으로 로그인해야 하며, 접근 권한이 없으면 GitHub에서 404 화면이 뜹니다.

- [13일차 · Python과 첫 프로그램](https://github.com/james-joobs/eunpyeong4-python-data-analysis/blob/main/lessons/day1/slides.pdf)
- [14일차 · 조건과 반복](https://github.com/james-joobs/eunpyeong4-python-data-analysis/blob/main/lessons/day2/slides.pdf)
- [15일차 · 함수와 CSV](https://github.com/james-joobs/eunpyeong4-python-data-analysis/blob/main/lessons/day3/slides.pdf)
- [16일차 · pandas로 데이터 다루기](https://github.com/james-joobs/eunpyeong4-python-data-analysis/blob/main/lessons/day4/slides.pdf)
- [17일차 · 집계 분석과 데이터 시각화](https://github.com/james-joobs/eunpyeong4-python-data-analysis/blob/main/lessons/day5/slides.pdf)
- [18일차 · 머신러닝 기초와 분석 보고](https://github.com/james-joobs/eunpyeong4-python-data-analysis/blob/main/lessons/day6/slides.pdf)

</details>

## 최종 결과물과 배운 점

[주문 정제 노트북](<day16(16일차)/day-16-order-cleaning.ipynb>)에서 결측 단가를 상품군별 중앙값으로 채우면 채널별 중앙값을 쓸 때보다 할인 전 합계가 2,327,650원 높았습니다. 정제한 1,978행을 똑같이 써도 단가를 채우는 기준에 따라 결과가 달라졌습니다.

[와인 품종 분류 비교표](<day17(17일차)/wine-classification/README.md>)에서는 시험용 와인 36개를 따로 빼 두고 나머지 142개로 입력 특성을 골랐습니다. [로스터리 방문 후보표](<day18(18일차)/roastery-location-analysis/results/roastery_top5_candidates.csv>)에는 점포 수와 매출 보정 전후 값을 함께 남겼습니다.

[전체 학습 기록](../README.md) · [첫 화면](../../README.md)
