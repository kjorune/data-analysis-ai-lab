# 데이터 분석과 AI 공부 기록

데이터 분석을 배우면서 매장 매니저와 소상공인이 운영에 쓸 도구를 AI로 만들어 보고 있다.

피드백이나 제안은 [kjorune@gmail.com](mailto:kjorune@gmail.com)으로 받는다.

[일차별 학습 기록](<study(학습)/README.md>) · [프로젝트별 최종 결과물과 배운 점](<projects(프로젝트)/README.md>) · [AI 실습](<ai-labs(AI실습)/README.md>) · [매장 자동화 구상](<automation(자동화)/README.md>)

## 새싹에서 배운 것과 기술 스택

![Python](assets/tech-stack/python.png) ![pandas](assets/tech-stack/pandas.png) ![Jupyter](assets/tech-stack/jupyter.png) ![scikit-learn](assets/tech-stack/scikitlearn.png) ![PostgreSQL](assets/tech-stack/postgresql.png) ![SQLite](assets/tech-stack/sqlite.png) ![Streamlit](assets/tech-stack/streamlit.png) ![Claude](assets/tech-stack/claude.png) ![uv](assets/tech-stack/uv.png) ![Git](assets/tech-stack/git.png)

| 주제 | 직접 다룬 질문과 배운 점 |
| --- | --- |
| [분석 기획](<study(학습)/01_analysis-planning(분석서만들기)/README.md>) | 한 매장의 판매 기록과 메뉴별 검색 추이를 비교해 여름과 겨울에 시험할 음료를 골랐다. |
| [가설 검정](<study(학습)/01_analysis-planning(분석서만들기)/day05(5일차)/README.md>) | 점심시간(11~14시) 매출 비중을 비교했다. 평일 하루 매출이 주말보다 높은 상권 33곳의 중앙값은 43.63%, 나머지 19곳은 32.03%였다. |
| [SQL](<study(학습)/02_sql(SQL)/README.md>) | 호텔 검색 결과가 0건이면 다음에는 결과가 나올까? GPT의 도움을 받아 SQLite의 `LEAD()`로 같은 세션에서 바로 다음 검색을 찾았다. |
| [Python과 pandas](<study(학습)/03_python(파이썬)/day16(16일차)/data-cleaning.md>) | 주문 상품 1,978행에서 빠진 단가를 상품군별 중앙값으로 채웠을 때, 채널별 중앙값을 썼을 때보다 할인 전 매출이 2,327,650원 높았다. |
| [머신러닝](<study(학습)/03_python(파이썬)/day17(17일차)/wine-classification/README.md>) | 학습용 와인 142개로만 특성을 골랐다. 한 번의 시험에서 와인 36개 중 처음 정한 특성으로는 31개, 학습 자료에서 고른 특성으로는 36개의 품종을 맞혔다. |
| [BI와 실험 설계](<study(학습)/04_bi(BI)/README.md>) | 퍼널의 단계마다 누구를 분모에 넣는지 정했다. A/B 테스트에서는 배정 전 구매가 섞이지 않도록 배정일과 관측 기간부터 정했다. |
| [AI 활용](<ai-labs(AI실습)/README.md>) | 상권 분석에서는 내가 정한 조건을 AI가 코드로 옮겼다. 호텔 검색에서는 AI와 작성한 SQL로 팀이 발표한 회복률을 다시 계산했다. |

[분석서 만들기 교안과 과제](<study(학습)/01_analysis-planning(분석서만들기)/README.md#강의-교안과-실습>) · [Python 교안과 실습](<study(학습)/03_python(파이썬)/README.md#강의-교안과-실습>)

강의별 실습과 결과물은 누구나 볼 수 있다. 교안 PDF는 수강 계정으로 열 수 있다.

## 개인 과제 · 로스터리카페를 옮긴다면 어디부터 가 볼까?

서울 상권 1,650곳에서 준공업지역이 면적의 절반 이상이고 커피·음료의 평일 하루 매출이 주말보다 높은 상권 33곳을 추렸다. 처음에 3위였던 문래역은 점포가 3곳뿐인데 점포당 추정매출이 유난히 높았다. 문래역은 현장에서 확인하기로 하고 나머지 32곳의 점수를 다시 계산했다.

2025년 4분기 점포당 매출을 점포 수에 따라 보정했다. 이 매출과 2026년 6월 외국인 유입의 비중을 여섯 가지로 바꿔도 **구로디지털단지, 성수역, 가산디지털단지, 문래동주민센터**는 매번 상위 5곳에 들었다.

[![외국인 유입 비중에 따라 1위가 가산디지털단지에서 구로디지털단지, 성수역으로 바뀌는 순위 그래프](<study(학습)/03_python(파이썬)/day18(18일차)/roastery-location-analysis/figures/weight-sensitivity-day18.png>)](<study(학습)/03_python(파이썬)/day18(18일차)/roastery-location-analysis/notebooks/02-location-scoring.ipynb>)

이전 조건과 외국인 유입 지표는 내가 정했다. AI가 제안한 매출 80%, 외국인 유입 20%를 기본값으로 택했고, 공간 계산과 순위 비교 코드는 AI가 작성했다.

**문래역을 검토하면서 배운 점**

점포당 매출만으로 순위를 매기면 세 점포의 실적을 상권 전체의 특성으로 오해하기 쉽다. 그래서 최종 후보표에 점포 수와 보정 전후 매출을 함께 적었다.

[최종 방문 후보 5곳과 점수표](<study(학습)/03_python(파이썬)/day18(18일차)/roastery-location-analysis/results/roastery_top5_candidates.csv>) · [처음 세운 기준](<study(학습)/01_analysis-planning(분석서만들기)/day06(6일차)/roastery-relocation-portfolio.md>) · [순위가 달라진 이유](<study(학습)/03_python(파이썬)/day18(18일차)/roastery-location-analysis/README.md>) · [데이터와 분석 과정](<study(학습)/03_python(파이썬)/day18(18일차)/roastery-location-analysis/analysis-process.md>)

## 팀 프로젝트별 최종 결과물과 배운 점

| 프로젝트와 최종 결과물 | 내가 맡은 일과 팀 결과 | 배운 점 |
| --- | --- | --- |
| [일본 호텔 검색](<projects(프로젝트)/01_hotel-search(호텔검색_미니프로젝트)/README.md>)<br>[회복률 그래프](<projects(프로젝트)/01_hotel-search(호텔검색_미니프로젝트)/results/search-recovery-funnel.png>) · [발표](<projects(프로젝트)/01_hotel-search(호텔검색_미니프로젝트)/presentation/README.md>) | 재검색을 셀 기준과 예외를 정했다. 참여자 41명의 검색을 살폈다. 결과 0건 뒤 같은 세션에서 다시 검색한 140건 중 **24건(17.1%)**에서 바로 결과가 나왔다. | 다시 시도했을 때의 회복률을 구하려고 후속 검색이 없는 7건을 분모에서 뺐다. 이 7건만으로는 이탈 여부를 알 수 없었다. |
| [테이렌 1차 · SIEM봤다](<projects(프로젝트)/02_siem-email(SIEM봤다_테이렌1차)/README.md>)<br>[모델 비교표](<projects(프로젝트)/02_siem-email(SIEM봤다_테이렌1차)/presentation/slides/slide-16.jpg>) · [발표](<projects(프로젝트)/02_siem-email(SIEM봤다_테이렌1차)/presentation/README.md>) | 팀장으로서 사건 기간 안에 경보가 울렸는지 평가하자고 제안했다. 합성 로그에서 사건 사용자 70명 중 Z-score는 29명, 채널별 Isolation Forest는 33명을 찾았다. | 한 사람에게 여러 날 경보가 울릴 수 있다. 두 방식의 경보량을 842행씩 맞추고, 그중 몇 명을 찾았는지 따로 비교했다. |
| [테이렌 2차 · TEIREN SIEM](<projects(프로젝트)/03_teiren-siem(테이렌2차)/README.md>)<br>[탐지 결과](<projects(프로젝트)/03_teiren-siem(테이렌2차)/presentation/slides/slide-21.jpg>) · [발표](<projects(프로젝트)/03_teiren-siem(테이렌2차)/presentation/README.md>) | Snowflake에서 로그를 조인해 시각이 맞지 않는 사례를 찾았다. 팀은 업무 세션 146개 중 **4개를 조사 대상**으로 골랐다. | 같은 시각에 같은 서버에 남은 기록만으로는 누가 한 일인지 알기 어려웠다. 식별자로 확인한 연결과 추정한 연결을 나눴다. |

[프로젝트별 중간 집계와 노트북](<projects(프로젝트)/README.md>) · [원본 GitHub 저장소](docs/original-repositories.md) · [분석에 쓴 프롬프트](docs/analysis-prompts.md)

## 기술 스택과 활용 범위

- **PostgreSQL·PostGIS**로 [상권별 공간 집계 방법](<study(학습)/02_sql(SQL)/day12(12일차)/roastery-query-notes.md>)을 정리했다. **SQLite**로 [호텔 검색 회복률](<projects(프로젝트)/01_hotel-search(호텔검색_미니프로젝트)/appendix(부록)/day31(31일차)/hotel-zero-result-recovery.md>)을 검산하고 **Snowflake**에서 [보안 로그 통합 쿼리](<projects(프로젝트)/03_teiren-siem(테이렌2차)/analysis-process.md>)를 실행했다.
- **Python·Jupyter**에서 pandas로 주문을 정리하고 scikit-learn으로 와인 품종을 분류했다. **Power BI**에서는 필터로 화면에 표시할 범위를 바꾸는 법을 배웠다.
- **Streamlit**으로 만든 테이렌 발표용 대시보드는 내가 시안을 고르고 수정할 내용을 정했다. 화면은 AI가 구현했다.
- **Claude·uv·Git**을 쓴 [Windows 실습](<ai-labs(AI실습)/claude-agent-windows/README.md>)에서 웹 실행 방식과 경로 테스트를 고쳤다. 이 경험을 바탕으로 [월 매출 변화를 설명하는 도구](<automation(자동화)/README.md>)를 구상했다.

<details>
<summary><strong>폴더 구조와 자주 쓰는 명령</strong></summary>

```text
data-analysis-ai-lab/
├── study(학습)/          분석 기획 · SQL · Python · BI
├── projects(프로젝트)/  호텔 검색 · 테이렌 1차 · 테이렌 2차
├── ai-labs(AI실습)/    Claude 에이전트 실습
├── automation(자동화)/  매출 분석과 근무표 구상
├── docs/                프로젝트 원본 링크와 분석 프롬프트
└── assets/              기술 스택 아이콘
```

Python이 설치된 환경에서 저장소를 내려받고 Jupyter를 연다.

```sh
git clone https://github.com/kjorune/data-analysis-ai-lab.git
cd data-analysis-ai-lab
python -m pip install notebook pandas numpy matplotlib seaborn scikit-learn scipy
python -m notebook
```

[와인 분류](<study(학습)/03_python(파이썬)/day17(17일차)/wine-classification/feature-selection.ipynb>)는 scikit-learn에 포함된 데이터를 쓴다. 팀 프로젝트 노트북은 저장소에 있는 집계표를 읽는다. [주문 정제 실습](<study(학습)/03_python(파이썬)/day16(16일차)/day-16-order-cleaning.ipynb>)은 GitHub에서 실행 결과를 볼 수 있고, 다시 실행하려면 수업용 `shop_orders.csv`가 필요하다.

[기술 아이콘 출처](assets/tech-stack/SOURCES.md)

</details>
