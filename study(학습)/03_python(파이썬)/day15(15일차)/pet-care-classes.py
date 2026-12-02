"""Day 3: 내 주제 코드를 클래스로 다시 써 보기 (빈칸 템플릿).

날짜: 2026/08/08
주제: 강아지와 오전 일과
"""
import random

# -----------------------------------------------------------------------------
# 1. 내 주제의 데이터
# -----------------------------------------------------------------------------

trash_can = "쓰레기 통" 
#공원에 있는 사물

walk_tools = ["하네스", "배변봉투"] #산책 준비도구

toys = ["원반", "공"] #강아지 놀이 도구

treats = ["강아지 우유", "강아지 육포","강아지 뼈다귀"] #강아지 간식

places = {"home" : "집", "park" : "공원"}

owner_info = {
    "age" : "30",
    "name" : "김형욱",
    "cignificant" : "반려견을 아끼며 주민들과 친화력이 좋다. 루틴한 생활을한다."
}

pet_info = {
    "name" : "보리",
    "dog_breed" : "스피츠",
    "age" : "2",
    "cignificant" : "호기심이 많고 식욕이 왕성하다. 야외배변을 한다. 다른 강아지들을 경계하고 사람을 잘 따른다. 활동적이다. 동물병원에서는 긴장한다. "
}

# -----------------------------------------------------------------------------
# 2. 작은 단위를 나타내는 클래스
#    Day 2에서 문자열 하나였던 것을 객체로 만들어 봅니다.
# -----------------------------------------------------------------------------

class Owner():
    """
    강아지 주인 클래스이다. 
    
    """

    def __init__(self, owner_info):
        self.name = owner_info["name"]
        self.age = owner_info["age"]
        self.cignificant = owner_info["cignificant"]
        #초기화
    def put_harness(self, pet):
        print(f"{self.name}이 {pet.name}에게 하네스를 입힌다")
        pet.wear_harness() #하네스가 입혀졌다
    
    def waiting(self, pet): #강아지 행동 기다리기
        print(f"{pet.name}을 기다린다")
        #강아지 행동이 끝날때까지 기다린다
        
    def potty_pick(self): #야외배변 챙기기
        print(f"{self.name}은 강아지 배변을 챙긴다")
        
    def potty_trash(self, trash_can): #야외배변 버리기
        print(f"{self.name}은 {trash_can}에 강아지 배변을 버린다")

    def play_toy(self, pet, toys): #놀이도구 던지기
        print(f"{self.name}이 {toys}을 던진다.")
        pet.play_toys(toys)
            
    
    def give_treat(self, pet, treats): #랜덤을 활용해봤습니다. 밑에 루틴에 넣었어요.
        # selected_treat = random.choice(treats) < 1.0
        # print(f"{self.name}은 {selectred_treat}를 꺼냈다.")
        # print(f"{self.name}은 {pet.name}에게 {selected_treat}를 줬다.")
        print(f"{self.name}이 {pet.name}에게 {treats}를 준다.")
        pet.eat_treat(treats)

class Pet():
    """
    강아지 클래스
    """
    
    def __init__(self, pet_info):
        self.name = pet_info["name"]
        self.dog_breed = pet_info["dog_breed"]
        self.age = pet_info["age"]
        self.cignificant = pet_info["cignificant"]
        self.harness = False
        self.hungry = False
         #초기화
    def wear_harness(self):
        self.harness = True
        print(f"{self.name}에게 하네스가 입혀졌다") #하네스 입히기

    def wait(self, owner):
        print(f"{self.name}가 {owner.name}를 기다린다") #주인 기다리기

    def sniff(self):
        print(f"{self.name}가 주변 냄새를 맡는다") #산책시 냄새맡기 행동
        
    def marking(self, owner):
        print(f"{self.name}은 마킹한다")
        print(f"{owner.name}은 {self.name}을 기다린다") #산책시 마킹하기 행동

    def react(self, other_puppy, owner): #다른 강아지 조우했을때 행동
        if other_puppy == "친한 강아지":
            print(f"{self.name}가 {other_puppy}에게 꼬리를 흔든다.")
        else:
            print(f"{self.name}가 {other_puppy}를 보고 으르렁거린다.")
            print(f"{owner.name}이 {self.name}를 진정시킨다.")
        
    def potty(self, owner) : #야외배변시 행동
        print(f"{self.name}은 주변을 둘러본다")
        print(f"{self.name}은 야외배변한다.")
        print(f"{self.name}은 {owner.name}을 기다린다")

    def play_toys(self, toys) : #놀아주기 행동
        print(f"{self.name}가 {toys}을 물어온다")
        self.hungry = True
        print(f"{self.name}가 배고파 보인다")

    def eat_treat(self, treats) : #간식먹기 행동
        print(f"{self.name}가 {treats}를 먹는다")
        self.hungry = False

# -----------------------------------------------------------------------------
# 3. 주제 전체를 맡는 클래스
# -----------------------------------------------------------------------------

# -----------------------------------------------------------------------------
# 4. 여러 개를 모아 관리하는 클래스
#    객체 안에 다른 객체를 담아 두는 구조입니다.
# -----------------------------------------------------------------------------

        
class M_routine():
    #아침 산책 루틴
    def __init__(self, places, owner, pet, walk_tools, toys, treats, trash_can):
        self.home = places["home"]
        self.park = places["park"]
        self.owner = owner
        self.pet = pet
        self.walk_tools = walk_tools
        self.toys = toys
        self.treats = treats
        self.trash_can = trash_can

    def prepare_walk(self): #1. 산책 준비
        print(f"\n[산책 준비 - {self.home}]")
        self.pet.wait(self.owner)
        for tool in self.walk_tools:
            print(f"산책 도구 준비 : {tool}")

        self.owner.put_harness(self.pet)

    def go_walk(self): #2. 산책하기
        print(f"{self.owner.name}과 {self.pet.name}가 산책한다.")
        #낯선 강아지를 만날 확률 20%. 친한 강아지, 낯선 강아지 각각 50%
        if random.random() < 0.2:
            other_puppy = random.choice(["친한 강아지", "낯선 강아지"])
            print(f"{other_puppy}를 만났다.")
            self.pet.react(other_puppy, self.owner)
        else:
            print("다른 강아지를 만나지 않았다.")

        walk_count = 0 #산책 이벤트
        while walk_count < 3:
            action = random.choice(["냄새 맡기", "마킹하기", "계속 걷기"])

            if action == "냄새 맡기":
                self.pet.sniff()
                self.owner.waiting(self.pet)
            elif action == "마킹하기":
                self.pet.marking(self.owner)
                self.owner.waiting(self.pet)
            else:
                print("둘이서 계속 산책한다.")

            walk_count += 1

    
    def potty(self): #3. 야외배변
        print("[야외 배변]")
        self.pet.potty(self.owner)
        self.owner.potty_pick()
        self.owner.potty_trash(self.trash_can)

    def play(self): #4. 놀아주기
        print("[놀아주기]")
        selected_toy = random.choice(self.toys)
        self.owner.play_toy(self.pet, selected_toy)

    def treat(self): #5. 간식주기
        print("[간식주기]")
        if self.pet.hungry:
            selected_treat = random.choice(self.treats)
            self.owner.give_treat(self.pet, selected_treat)
        else:
            print(f"{self.pet.name}는 아직 배고프지 않다.")

    def run(self): #6. 일과 루틴 변수? 함수?
        print("아침 일과를 시작한다.")
        self.prepare_walk()
        self.go_walk()
        self.potty()
        self.play()
        self.treat()
        print("\n아침 일과를 마친다.")


# # -----------------------------------------------------------------------------
# # 5. 실행하기
# # -----------------------------------------------------------------------------

def main():
    me = Owner(owner_info)
    bori = Pet(pet_info)


    m_routine = M_routine(
        places,
        me,
        bori,
        walk_tools,
        toys,
        treats,
        trash_can,
    )
    m_routine.run()

if __name__ == "__main__":
    main()


# -----------------------------------------------------------------------------
# 6. 다 만들고 나서 한 번씩 볼 것
# -----------------------------------------------------------------------------

# 잘 굴러가는지
#   - 오류 없이 끝까지 실행되나요? 어찌 완성했습니다.
#   - print만 하고 아무것도 안 돌려주는 메서드는 없나요? 저는 어째 리턴이 거의 없습니다.
#   - while이 언젠가 멈추나요? 산책시 카운팅해서 이벤트 발생이 3회가 되면 멈춤니다.
#
# 읽기 좋은지
#   - 변수와 함수 이름은 영어 snake_case인가요? 넵
#   - 클래스 이름은 첫 글자가 대문자인 CamelCase인가요? (MyProject) 넵
#   - 클래스와 메서드마다 한 줄 설명이 붙어 있나요? 넵
#
# 클래스답게 썼는지
#   - 속성 앞에 self.를 빠짐없이 붙였나요? 넵
#   - 값이 두 군데에 따로 저장되어 있진 않나요? 그런것 같습니다.
#   - 값만 바꿔서 객체를 하나 더 만들 수 있나요? 네. 강아지 생성 가능합니다.


# -----------------------------------------------------------------------------
# 7. 스스로 정리하기 (답할 수 있는 것만 적어 보세요)
# -----------------------------------------------------------------------------

# Q1. Day 2 코드에서 제일 불편했던 건 뭐였나요?
# -> 함수를 선언하고 일일히 실행한게 불편한점이었던것 같습니다.

# Q2. 어떤 값이 self의 속성이 되었나요?
# -> 따로 리스트로 선언하거나 함수로 선언한것들이 속성이 되었습니다.

# Q3. 어떤 함수가 어떤 메서드가 되었나요?
# -> 행위자가 하는 행위들. 전체 주제 저같은 경우 아침 산책 루틴에서 절차들이 메서드가 되었습니다.

# Q4. 객체를 두 개 이상 만들어 보니 어떤 점이 편했나요?
# -> 실행시 함수에 클래스만 부여해서 실행이 가능한게 편하다고 생각이 듭니다.

# Q5. 다음에 더 손보고 싶은 부분은 어디인가요?
# -> 지금은 rpg 게임에서 시나리오 진행하는 느낌인데 객체끼리 상호작용도 가능할것 같습니다.
