# 14일차 자료구조 메모

산책 도구처럼 하나씩 꺼내 쓸 값은 리스트에 담았다. 행동 이름으로 설명을 찾을 때는 딕셔너리를 썼다. [반려견 오전 일과 코드](pet-care.py)의 `walk_tools`와 `owner_role`에서 두 구조를 볼 수 있다.

- 리스트는 `for tool in walk_tools:`처럼 반복문으로 꺼내 쓴다.
- 딕셔너리에서는 `owner_role["prepare_walk"]`처럼 키로 연결된 값인 `"산책준비하기"`를 찾는다.
- 함수가 `return`으로 값을 돌려주지 않으면 호출 결과는 `None`이다. 일과 코드의 `prepare_walk()`는 `"산책출발"`을 반환한다.

산책 순서와 행위자별 행동은 [산책 절차 메모](walk-planning-notes.md)에 남겼다.
