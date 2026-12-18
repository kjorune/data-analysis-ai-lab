# 11일차 · 조인과 연결 뒤 행 수

2026년 8월 3일

수업에서는 어느 열로 표를 연결할지 정하고, 한 행에 여러 건이 붙는 경우와 짝이 없는 경우를 살폈습니다. `LEFT JOIN`에서 오른쪽 표의 조건을 `ON`에 두면 조건에 맞는 짝이 없어도 왼쪽 행이 남습니다.

호텔 검색 팀 과제에서는 조인 뒤 같은 사용자나 행동이 여러 번 세어졌는지 확인하는 기준을 남겼습니다. [호텔 검색 집계 점검 메모](<../../../projects(프로젝트)/01_hotel-search(호텔검색_미니프로젝트)/appendix(부록)/day31(31일차)/notes-from-day31.md>)

## SQLite 설명용 예시

AI가 만든 가상 신청 자료입니다. 아래 쿼리는 프로그램 3개를 읽고 4행을 반환합니다. 판화는 2회차 신청 2건이 각각 붙습니다. 도예와 한지도 남고 신청 ID는 `NULL`입니다.

```sql
WITH programs(program_id, title) AS (
    VALUES (1, '판화'), (2, '도예'), (3, '한지')
),
registrations(registration_id, program_id, session_no) AS (
    VALUES (11, 1, 2), (12, 1, 2), (13, 2, 1)
)
SELECT p.program_id, p.title, r.registration_id
FROM programs AS p
LEFT JOIN registrations AS r
    ON r.program_id = p.program_id AND r.session_no = 2
ORDER BY p.program_id, r.registration_id;
```
