# day08(8일차) SQL 기본 문법과 데이터 변경

- 날짜: 2026-07-29
- 커리큘럼: 조건 기반 데이터 추출 및 정제
- 주제: SQL 기본 문법과 데이터 변경
- 요약: 데이터베이스를 설계하는 순서와 SQL 문장을 배웠다. 테이블 구조를 정한 뒤 행을 추가하거나 변경할 때 어떤 규칙을 적용할지 살폈다.

## 수업 주요 내용

(강사 자료 요약)

- **파일 시스템과 DBMS**: 업무마다 파일을 따로 관리하면 같은 값이 여러 곳에 생기고 수정 결과가 어긋날 수 있다. 여러 업무가 공유하는 값을 함께 관리할 때 DBMS를 쓴다.
- **데이터베이스 설계 단계**: 요구사항을 모은 뒤 개념, 논리, 물리 설계로 구체화한다. 처음에는 업무 대상과 관계를 정하고, 구현 단계에서 자료형과 제약을 고른다.
- **3층 스키마**: 사용자에게 보이는 구조, 전체 논리 구조, 물리 저장 구조를 나눠 보는 모델이다. 저장 방식이 바뀌어도 사용자가 읽는 내용에 미치는 영향을 줄이는 이유를 설명할 때 쓴다.
- **SQL 문장 분류**: DDL은 구조를 정의하고 DML은 데이터를 다룬다. DCL은 권한을, TCL은 여러 변경을 한 작업으로 묶어 확정하거나 취소하는 일을 맡는다.
- **기본키와 외래키 제약**: 기본키는 행을 구별하고 외래키는 다른 테이블의 행과 관계를 맺는다. 참조할 값이 실제로 있는지 검사하도록 테이블에 제약을 설정할 수 있다.
- **행 추가, 수정, 삭제**: INSERT로 행을 만들고 UPDATE와 DELETE로 기존 행을 바꾸거나 지운다. 수정과 삭제 전 같은 조건으로 조회해 대상 행을 확인한다.

## 진행 내용

본인 실습 기록 없음

## 예시 쿼리 (AI 작성, 본인 실습 아님)

SQLite에서 별도 데이터 없이 실행할 수 있다. 공방 예약표에서 수정과 삭제할 행을 먼저 조회하고, 변경을 되돌리는 순서를 본다.

```sql
CREATE TABLE workshop_bookings (
    booking_id INTEGER PRIMARY KEY,
    places INTEGER NOT NULL
);
INSERT INTO workshop_bookings VALUES (1, 2), (2, 1);

BEGIN TRANSACTION;
SELECT booking_id, places FROM workshop_bookings WHERE booking_id IN (1, 2);
UPDATE workshop_bookings SET places = 3 WHERE booking_id = 1;
DELETE FROM workshop_bookings WHERE booking_id = 2;
SELECT booking_id, places FROM workshop_bookings ORDER BY booking_id;
ROLLBACK;
```

## 결과물

- 별도 공개 파일 없음
