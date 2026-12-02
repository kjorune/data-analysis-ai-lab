# 데이터 분석과 AI 공부 기록

데이터 분석을 배우면서 매장 매니저와 소상공인이 운영에 쓸 도구를 AI로 만들어 보고 있습니다.

피드백이나 제안은 [kjorune@gmail.com](mailto:kjorune@gmail.com)으로 부탁드립니다.

[학습](<study(학습)/README.md>) · [프로젝트](<projects(프로젝트)/README.md>) · [자동화](<automation(자동화)/README.md>) · [AI 실습](<ai-labs(AI실습)/README.md>)

## 내 작업물 소개

| 작업물 | 결과와 판단 | 내 작업 |
| --- | --- | --- |
| [로스터리카페 이전 후보 상권 분석 · 학습 과제](<study(학습)/03_python(파이썬)/day18(18일차)/roastery-location-analysis/README.md>) | 서울 상권에서 현장 방문 후보 5곳을 골랐습니다. 가중치를 바꿔 비교했을 때도 3곳은 상위 5곳에 남았습니다. | 로스터리카페 이전 문제를 골랐고 준공업지역을 조건으로, 외국인 유입을 지표로 정했습니다. 매출 80 대 외국인 유입 20 가중치와 서울 상권 1,650곳 전체를 비교하는 안은 AI가 제안했고 제가 채택했습니다. 공간 계산 코드는 AI가 작성했습니다. |
| [호텔 검색 행동 분석](<projects(프로젝트)/01_hotel-search(호텔검색_미니프로젝트)/README.md>) | 실험용 사이트에서 결과 0건 뒤 이어진 검색 140건 중 24건에서 다음 검색 결과가 나왔습니다. 1만 명 합성 결과는 따로 정리했습니다. | 지표 초안과 정제 방침을 정했고 테이블 설계에 참여했습니다. 실험 설계에 한계를 확인한 뒤 퍼널에서 볼 질문을 0건 뒤 회복률로 바꿨습니다. 사이트는 팀원이 만들었습니다. |
| [SIEM봤다 · 이메일·로그온 이상행동 분석](<projects(프로젝트)/02_siem-email(SIEM봤다_테이렌1차)/README.md>) | 팀은 같은 경보량에서 비교한 뒤 어떤 행동이 점수를 올렸는지 설명할 수 있는 Z-score 규칙을 선택했습니다. | 팀장으로 사건 기간 평가를 제안했고 라벨은 검증에만 쓰기로 했습니다. 팀원과 행동지표를 골랐고 AI가 작성한 Isolation Forest 설계안의 입력 지표와 평가 기간을 살폈습니다. |
| [TEIREN SIEM · 보안 로그 세션 분석](<projects(프로젝트)/03_teiren-siem(테이렌2차)/README.md>) | 같은 종류의 신호에서 세션별 최고점만 남기고 서로 다른 종류의 점수를 더했습니다. 146개 세션 중 4개가 경보 기준을 넘었습니다. | Snowflake에서 조인을 실행해 시각 연결 문제를 짚고, 사건 B의 행위자 추정 근거가 부족하다고 지적했습니다. AI가 쓴 정규화·통합 SQL을 실행했고 탐지 기준을 조사했습니다. |

![서울 상권 1,650곳에서 현장 방문 후보 5곳을 고른 과정](<study(학습)/03_python(파이썬)/day18(18일차)/roastery-location-analysis/figures/candidate-funnel.png>)

## 학습

- [분석서 만들기](<study(학습)/01_analysis-planning(분석서만들기)/README.md>) · 운영 질문을 지표와 가설로 바꿨습니다.
- [SQL](<study(학습)/02_sql(SQL)/README.md>) · 조건, 조인, 집계를 정리했습니다. [호텔 검색 회복률 SQL](<projects(프로젝트)/01_hotel-search(호텔검색_미니프로젝트)/appendix(부록)/day31(31일차)/hotel-zero-result-recovery.md>)은 팀 집계를 GPT 도움으로 다시 확인한 후속 실습입니다.
- [파이썬](<study(학습)/03_python(파이썬)/README.md>) · [주문 정제](<study(학습)/03_python(파이썬)/day16(16일차)/data-cleaning.md>)와 [와인 품종 분류](<study(학습)/03_python(파이썬)/day17(17일차)/wine-classification/README.md>)를 연습했습니다.
- [BI](<study(학습)/04_bi(BI)/README.md>) · 퍼널과 시각화, [A/B 테스트의 배정일과 관측 기간](<study(학습)/04_bi(BI)/day22(22일차)/assignment-and-observation-window.md>)을 정리했습니다.

## 프로젝트

| 프로젝트 | 분석 과정 | 발표 자료 |
| --- | --- | --- |
| [호텔 검색](<projects(프로젝트)/01_hotel-search(호텔검색_미니프로젝트)/README.md>) | [중간 집계와 노트북](<projects(프로젝트)/01_hotel-search(호텔검색_미니프로젝트)/analysis-process.md>) | [슬라이드 이미지](<projects(프로젝트)/01_hotel-search(호텔검색_미니프로젝트)/presentation/README.md>) |
| [SIEM봤다](<projects(프로젝트)/02_siem-email(SIEM봤다_테이렌1차)/README.md>) | [중간 집계와 노트북](<projects(프로젝트)/02_siem-email(SIEM봤다_테이렌1차)/analysis-process.md>) | [슬라이드 이미지](<projects(프로젝트)/02_siem-email(SIEM봤다_테이렌1차)/presentation/README.md>) |
| [TEIREN SIEM](<projects(프로젝트)/03_teiren-siem(테이렌2차)/README.md>) | [중간 집계와 노트북](<projects(프로젝트)/03_teiren-siem(테이렌2차)/analysis-process.md>) | [슬라이드 이미지](<projects(프로젝트)/03_teiren-siem(테이렌2차)/presentation/README.md>) |

[원본 저장소와 발표 자료 위치](<docs/original-repositories.md>) · [분석 작업에 쓴 프롬프트](<docs/analysis-prompts.md>)

## 자동화

[매장 근무표 자동 생성 도구](<automation(자동화)/README.md>)를 정리 중입니다.

## AI 실습

[Claude 에이전트 Windows 실습](<ai-labs(AI실습)/claude-agent-windows/README.md>)에서 웹 데모와 MCP 설정 테스트를 고친 내용을 볼 수 있습니다.

## 기술 스택

![Python](<assets/tech-stack/python.png>)
![pandas](<assets/tech-stack/pandas.png>)
![PostgreSQL](<assets/tech-stack/postgresql.png>)
![SQLite](<assets/tech-stack/sqlite.png>)
![Jupyter](<assets/tech-stack/jupyter.png>)
![scikit-learn](<assets/tech-stack/scikitlearn.png>)
![Streamlit](<assets/tech-stack/streamlit.png>)
![Claude](<assets/tech-stack/claude.png>)
![uv](<assets/tech-stack/uv.png>)
![Git](<assets/tech-stack/git.png>)
