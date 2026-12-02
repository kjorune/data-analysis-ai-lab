# Day 2 과제: 강아지와 오전일과
"""
학습 문법
---------
- 자료구조: list, dict
- 제어문: if, for
- 함수: 매개변수, return, 함수 호출
"""

# -----------------------------------------------------------------------------
# 1. 명사를 찾아 변수와 자료구조로 표현
# -----------------------------------------------------------------------------

# 하나의 값은 문자열이나 정수로 표현한다.

trash_can = "쓰레기 통"

# 같은 종류의 값이 여러 개이면 리스트로 묶는다.

walk_tools = [
    "하네스",
    "배변봉투"
]

toys = [
    "원반",
    "공"
]

treats = [
    "강아지 우유",
    "강아지 육포",
    "강아지 뼈다귀"
]

## 조건을 판단할 때 사용할 리스트로 정리한다.
# 강아지 산책 행동
p_waiting_step = [
    "냄새맡기",
    "마킹하기"
]
# 야외배변 치우기
potty_step = [
    "강아지 배변 챙기기",
    "강아지 배변 버리기"
]

## 이름과 값을 연결해야 할 때는 딕셔너리를 사용한다.
# 내 역할
owner_role = {
    "prepare_walk": "산책준비하기",
    "go_walk": "산책하기",
    "potty": "야외배변 시키기",
    "waiting": "기다리기",
    "play": "놀아주기",
    "treat": "간식주기"
}

#강아지 역할
pet_role = {
    "p_prepare_walk": "산책 준비하는 주인 기다리기",
    "p_sniffing": "냄새맡기",
    "p_marking": "마킹하기",
    "p_go_walk": "주인과 산책하기",
    "p_arounding": "주변 둘러보기",
    "p_potting": "야외배변",
    "p_playing": "주인과 놀기",
    "p_treat": "간식먹기"
}

#연결 장소
places_by_purpose = {
    "park" : "공원",
    "home" : "집"
}



# -----------------------------------------------------------------------------
# 2. 행위를 찾아 함수로 정의
# -----------------------------------------------------------------------------

print("산책준비하기")
def prepare_walk(owner_role,pet_role):
    """산책준비하기"""
    for prepare_tools in walk_tools:
        print("-",prepare_tools)
    print("강아지 하네스 입히기")
    return "산책출발"
#print(prepare_walk(owner_role="prepare_walk",pet_role="p_prepare_walk"))

def go_walk(owner_role, pet_role, places_by_purpose):
    """산책하기"""
    if p_waiting_step == "냄새맡기" or "마킹하기":
        print("강아지 기다리기")
    else:
        print("계속걷기")
    return "잠깐쉬기"

## 산책을 간다 -> 장소 공원 도착 -> 강아지 행동(변수 리스트) -> 기다리기 -> 잠깐 쉬기 순서로 구현할 예정
# def go_walk(pet_role, places_by_purpose):
#     """산책하기"""
#         places_by_purpose = "park"
#         print("공원에 도착한다")
#     if pet_role == "냄새맡기":
#         print("강아지 기다리기")
#     elif pet_role == "마킹하기":
#         print("강아지 기다리기")
#     else:    
#         print("계속걷기")
#     return "잠깐쉬기"
# print(go_walk(p_arounding, park))



def potty(owner_role, pet_role):
    """야외배변시키기"""
    
    for prepare_pottty in potty_step:
        print(prepare_pottty)
        print("주인 기다리기")
    return "야외배변 완료"


def play(owner_role, pet_role, toys):
    """놀아주기"""
    
    if toys == "원반":
        print("원반 던지기")
    else:
        print("공 던지기")
    return "강아지 배고파함"

def treat(owner_role, pet_role, treats):
    """간식주기"""
    if treats == "강아지 우유":
        print("강아지 우유 마시기")
    elif treats == "강아지 육포":
        print("강아지 육포 먹기")
    else :
        print("강아지 뼈다귀 먹기")
    return "집으로 돌아가기"

# -----------------------------------------------------------------------------
# 3. 절차와 같은 순서로 함수 호출
# -----------------------------------------------------------------------------

# 1) 산책준비를 한다
prepare_walk(owner_role="prepare_walk",pet_role="p_prepare_walk")

# 2) 강아지랑 산책하기
print(go_walk(owner_role="go_walk"
              ,pet_role="p_go_walk",places_by_purpose="park"))

# 3) 야외배변 시키기
print(potty(owner_role="potty",pet_role="p_potting"))

# 4) 강아지 놀아주기
print(play(owner_role="play", pet_role="p_playing",toys="원반"))

# 5) 간식 주기
print(treat(owner_role="treat",pet_role="p_treat",treats="강아지 우유"))

print("오후엔 뭐할까?")