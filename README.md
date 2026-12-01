# 데이터 분석과 AI 공부 기록

데이터 분석을 배우면서 매장 매니저와 소상공인이 운영에 쓸 도구를 AI로 만들어 보고 있습니다. 계획 중인 프로젝트도 이곳에 공유하겠습니다.

피드백이나 제안은 [kjorune@email.com](mailto:kjorune@email.com)으로 부탁드립니다.

[대표 결과](#대표-결과) · [내 작업물](#내-작업물-소개) · [발표 자료](#발표-자료와-원본-저장소) · [기술 스택](#기술-스택) · [폴더 구조도](#폴더-구조도) · [기술 상세](#사용하는-기술-상세) · [자주 쓰는 명령](#자주-쓰는-명령)

## 대표 결과

**서울 상권 1,650곳에서 로스터리카페 이전 후보 5곳을 골랐습니다.** 상권 면적과 평일·주말 매출을 먼저 비교하고, 남은 후보에 매출과 외국인 유입 점수를 적용했습니다.

![서울 상권 1,650곳이 준공업지역 기준을 통과한 76곳, 매출강도 계산이 가능한 52곳, 평일 하루 매출이 앞선 33곳을 거쳐 현장 방문 후보 5곳으로 줄어든 과정](projects/roastery-location-analysis/figures/candidate-funnel.png)

실제 매물과 설비는 현장에서 확인할 항목입니다. [상권 선정 기준과 결과](projects/roastery-location-analysis/README.md)

## 기술 스택

![Python](assets/tech-stack/python.png)
![pandas](assets/tech-stack/pandas.png)
![PostgreSQL](assets/tech-stack/postgresql.png)
![SQLite](assets/tech-stack/sqlite.png)
![Jupyter](assets/tech-stack/jupyter.png)
![scikit-learn](assets/tech-stack/scikitlearn.png)
![Streamlit](assets/tech-stack/streamlit.png)
![Claude](assets/tech-stack/claude.png)
![uv](assets/tech-stack/uv.png)
![Git](assets/tech-stack/git.png)

## 내 작업물 소개

### 분석 프로젝트

| 프로젝트 | 결과와 판단 | 내 작업 |
| --- | --- | --- |
| [로스터리카페 이전 후보 상권 분석](projects/roastery-location-analysis/README.md) | 현장 방문 후보 5곳을 골랐습니다. 가중치를 바꿔 비교했을 때도 3곳은 상위 5곳에 남았습니다. | 추정매출, 직장인구, 용도지역을 비교하고 점수 가중치를 바꾸며 후보 순위를 확인했습니다. |
| [SIEM봤다 · 이메일·로그온 이상행동 분석](projects/siem-email-anomaly-detection/README.md) | 팀은 같은 경보량에서 두 방법을 비교한 뒤 어떤 행동이 점수를 올렸는지 설명할 수 있는 Z-score 규칙을 채택했습니다. | 하루 단위 행동지표와 사용자별 기준선을 설계하고 탐지 결과와 오탐 가능성을 검토했습니다. |
| [TEIREN SIEM · 보안 로그 세션 분석](projects/teiren-siem/README.md) | 같은 종류의 신호는 세션마다 최고점만 반영했습니다. 서로 다른 종류의 신호가 겹친 4개 세션이 경보 기준을 넘었습니다. | 팀원과 세션 연결과 과거 기준선을 검토했습니다. 탐지에 쓸 규칙과 행동지표, 위험점수와 경보 기준을 설계했습니다. |

호텔 검색 팀 프로젝트에서 합성 사용자 1만 명으로 검색 0건률과 회복률을 살펴봤습니다. 표의 차이는 모형에서 설정한 조건으로 얻은 값입니다. [호텔 검색 합성 시뮬레이션](projects/hotel-search-simulation/README.md)

### 공부 기록

[일차별 공부 기록](study-notes/daily/README.md)에서 Python과 BI 실습, 호텔 검색 팀 프로젝트 준비 메모를 순서대로 볼 수 있습니다.

- **SQL** · 호텔 검색 결과가 0건일 때 같은 세션의 다음 검색에서 결과가 나왔는지 확인했습니다. GPT의 도움으로 팀 집계와 수치를 맞췄고, 혼자 다시 풀 과제로 남겨뒀습니다. [회복률 실습](study-notes/sql/hotel-zero-result-recovery.md)
- **Python·pandas** · 결측값, 중복, 자료형 문제를 찾고 정제 전후에 건수와 값이 어떻게 달라졌는지 확인한 실습입니다. [데이터 정제 노트](study-notes/python-pandas/data-cleaning.md)
- **A/B 테스트** · 배정일과 관측 기간을 놓치면 실험 결과를 잘못 셀 수 있다는 점을 메모했습니다. [배정일과 관측 기간](study-notes/ab-testing/assignment-and-observation-window.md)

### AI 실습

| 실습 | 기록 |
| --- | --- |
| [와인 품종 분류](ai-labs/wine-classification/README.md) | scikit-learn의 Wine 데이터로 분류 모델을 연습했습니다. 학습 데이터에서 특성 4개를 고르고, 따로 둔 시험 데이터로 평가했습니다. |
| [Claude 에이전트 실습 환경](ai-labs/claude-agent-windows/README.md) | Windows에서 웹 데모를 Python 모듈로 실행할 수 있게 바꾸고, 운영체제별 경로 표기 차이를 MCP 설정 테스트에 반영했습니다. 로컬 실습에서 바꾼 코드를 정리했습니다. |

## 원본 데이터와 분석 과정

| 프로젝트 | 원본에서 결과까지 |
| --- | --- |
| 로스터리카페 상권 분석 | [서울시 공개 원본과 가공 CSV](projects/roastery-location-analysis/data/README.md) · [전처리와 주피터 노트북](projects/roastery-location-analysis/analysis-process.md) |
| 호텔 검색 합성 분석 | [생성 기준, 중간 검증, 결과 검산 노트북](projects/hotel-search-simulation/analysis-process.md) |
| SIEM봤다 | [일별 기준선, 입력 특성 검토, 모델 비교 노트북](projects/siem-email-anomaly-detection/analysis-process.md) |
| TEIREN SIEM | [정규화부터 경보까지의 집계와 검산 노트북](projects/teiren-siem/analysis-process.md) |

프로젝트별로 AI에게 요청한 분석 작업과 공개용으로 재구성한 예시를 정리했습니다. [분석 프롬프트](docs/analysis-prompts.md)

## 발표 자료와 원본 저장소

| 프로젝트 | 발표 자료 | 원본 GitHub |
| --- | --- | --- |
| 호텔 검색 팀 프로젝트 | [발표 슬라이드 이미지](projects/hotel-search-simulation/presentation/README.md) | [팀 저장소와 최종 PPT](docs/original-repositories.md#호텔-검색-팀-프로젝트) |
| SIEM봤다 | [발표 슬라이드 이미지](projects/siem-email-anomaly-detection/presentation/README.md) | [초기 설계와 코드](docs/original-repositories.md#siem봤다) |
| TEIREN SIEM | [발표 슬라이드 이미지](projects/teiren-siem/presentation/README.md) | [개인 공개본과 분석 코드](docs/original-repositories.md#teiren-siem) |

## 폴더 구조도

```text
data-analysis-ai-lab/
├── README.md
├── assets/tech-stack/                 README 기술 아이콘
├── projects/
│   ├── roastery-location-analysis/      서울 상권 비교와 현장 방문 후보
│   ├── hotel-search-simulation/        1만 명 합성 시뮬레이션과 지표 집계
│   ├── siem-email-anomaly-detection/   사용자별 기준선과 이상행동 검증
│   └── teiren-siem/                    세션 연결과 위험점수 설계
├── docs/                              분석 프롬프트와 원본 저장소
├── study-notes/
│   ├── daily/                         일차별 공부 노트
│   ├── sql/
│   ├── python-pandas/
│   └── ab-testing/
└── ai-labs/
    ├── wine-classification/
    └── claude-agent-windows/
```

## 사용하는 기술 상세

| 기술 | 어디에 썼는지 |
| --- | --- |
| **PostgreSQL · PostGIS** | 서울 상권 경계와 준공업지역이 얼마나 겹치는지 계산해 후보 상권을 추렸습니다. |
| **SQLite · SQL** | 같은 세션의 검색을 시간순으로 놓고, 결과가 0건이었던 검색의 바로 다음 검색을 찾았습니다. |
| **Python · pandas · Jupyter** | 분석할 표를 만들고, 정제 전후의 건수와 지표를 노트북에서 확인했습니다. |
| **scikit-learn** | Wine 데이터에서 분류에 쓸 특성을 고르고 시험 데이터로 평가했습니다. |
| **Streamlit** | TEIREN 팀 대시보드에서 세션 위험점수와 탐지 근거를 함께 보여줬습니다. |
| **Claude · MCP · uv** | 에이전트 웹 데모를 로컬에서 실행하고, Windows의 경로 표기 차이를 MCP 설정 테스트에 반영했습니다. |
| **Git** | 수정한 코드와 테스트의 차이를 확인하고 변경 내용을 커밋으로 남겼습니다. |

## 자주 쓰는 명령

### 와인 분류 노트북 열기

노트북은 scikit-learn에 포함된 Wine 데이터를 씁니다. 아래 명령은 저장소 최상위 폴더에서 실행합니다.

```sh
python -m pip install notebook numpy pandas matplotlib seaborn scikit-learn
jupyter notebook ai-labs/wine-classification/feature-selection.ipynb
```

### Claude 에이전트 웹 데모 실행

원본 저장소에 접근 권한이 있다면 내려받은 폴더에서 실행합니다. Windows에서 모듈로 실행하도록 바꾼 내용은 실습 페이지에 있습니다. [Windows 실습 기록과 실행 안내](ai-labs/claude-agent-windows/README.md)

```sh
uv sync
uv run agentkit-check
uv run agentkit-web
```

### Git에서 작업 내용 확인

```sh
git status --short
git diff
git log -5 --oneline
```
