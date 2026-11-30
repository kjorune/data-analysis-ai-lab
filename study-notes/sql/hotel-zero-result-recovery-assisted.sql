-- 2026-11-25 본인이 GPT 도움을 받아 작성한 쿼리. 혼자 쓴 쿼리가 아니다.
-- 실행 결과: 147, 140, 24 (팀 수치와 같음. Claude가 같은 데이터로 실행해 확인)

-- 1단계: 결과가 0건인 검색 147건
-- select count(*)
-- from search
-- where total_result_count = 0;

-- 2단계: 147건 중 다음 검색이 있는 140건
-- (아래 WITH 절을 그대로 두고 마지막 SELECT만 바꿔 실행)
-- SELECT COUNT(*) AS retry_count
-- FROM next_search
-- WHERE total_result_count = 0
--   AND next_search_id IS NOT NULL;

-- 3단계: 다음 검색에서 결과가 1건 이상 나온 24건
WITH next_search AS (
    SELECT
        session_id,
        search_id,
        search_time,
        total_result_count,
        LEAD(search_id) OVER (
            PARTITION BY session_id
            ORDER BY search_time, search_id
        ) AS next_search_id,
        LEAD(total_result_count) OVER (
            PARTITION BY session_id
            ORDER BY search_time, search_id
        ) AS next_result_count
    FROM search
)
SELECT COUNT(*) AS recovered_count
FROM next_search
WHERE total_result_count = 0
  AND next_search_id IS NOT NULL
  AND next_result_count > 0;
