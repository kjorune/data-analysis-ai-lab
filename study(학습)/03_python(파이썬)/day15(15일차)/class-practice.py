
"""
클래스 (교실, 등급) : 프로그래밍에서는 객체(object)
객체는 사물    
프로그래밍에서는 일종의 가상세계를 만드는 것과 비슷해요
가상세계는 사물이 있다. (사물이나 인물이나 장소나 우리가 정의를 내릴 수 있는 어떤 것들 다)
객체라 부릅니다.

우리가 객체를 만들어야 합니다 <- 클래스의 역할

예시
제가 만들고 싶은 객체는 자동차(Car)
"""

"""
자동차에는 바퀴가 있다. 문이 있고 트렁크, 엔진, 
자동차는 달린다. 멈춘다. 우회전, 좌회전,     

행위자 : 자동차
행위 : 달린다. 멈춘다. 우회전, 좌회전
속성 : 바퀴, 문, 트렁크, 엔진

이렇게 고민해서 하는 프로그래밍 방식을 객체지향언어 (Object-oriented programming, OOP)
OK - NPC 만들기

"""
#객체 명명시 맨 앞은 대문자 class Car():

class Car():
    ##속성을 위에 적고 행위(초기화)하고 함수는 아래에 적기
    ### 생성자 (constructor)
    def __init__(self):
        ## 멤버필드
        self.wheels = 4
        self.doors = 2
        self.trunk = 1
        self.engine = "6기통"

    # 메서드(Methond) (객체 안에 있는 함수를 메서드)
    def drive(self):
        print("부아앙~ 드라이브 시작")
    def stop(self):
        print("끼익 차 멈춤")
    def turn_right(self):
        print("띵동띵동 우회전 중")
    def turn_left(self):
        print("좌아아아회전~~~")
 
# car = Car()
# car.drive()
# car.stop()
# car.turn_left()
# car.turn_right()

class Cooker ():
    def __init__(self): #생성자(init)을 활용해 초기화한다. 함수에 조건에 해당하는 부분?이 파라미터?
        pass
    # def shop_for_ingredients(self):
    # def prepare_ingredients(self):
    # def cook_soop(self):    
    # def plate_soup(self):
    # def taste_soup(self):
    
    def make(self, make_time, make_owner) : 
            print(make_time)
            print(make_owner)

from datetime import datetime   #파이썬 개발자가 제공해준 시간이라는 클래스가 있다. 파이썬 기본 라이브러리 설명을 들음
make_time = datetime.today()
make_owner = datetime.today()
make_owner = "홍길동"

cooker = Cooker()
cooker.make(make_time, make_owner)



# eunpyeong_cooker = Cooker()  #생성된 캐릭터에 객체를 부여한다
# eunpyeong_cooker.shop_for_ingredients #객체안에 생성된 행동을 실행한다
# eunpyeong_cooker.taste_soup
# eunpyeong_cooker.plate_soup
##클래스는 남에게 주기도 좋고 받기도 좋다.(공유성이 좋다.) 클래스 코드만 넘겨줘서 상대방은 클래스만 호출하고 정의된 매서드의 행위로 코드를 실행한다.

# my_car = Car()
# print(my_car)
# print(my_car.wheels)
# print(my_car.trunk)

""" 
우리의 가상세계에서는 내가 만든 자동차가 (스펙이 동일한) 여러대 있을 수도 있음
내가 만든 자동차를 여러개 초기화 해야한다

여러개를 만들어야 한다는 걸 "동적할당"한다.
"정적할당" 프로그램상에서 정적으로 할당하는 건 다루지 않아요
프로그램에서는 오로지 동적으로 객체를 할당하는 것만 상정합니다.

프로그램에는 코드작성함 -> python3 실행
이게 가능한 이유는 파이썬은 인터프리터 기반 언어라서 가능합니다.
인터프리터는 번역기 (from lang : 파이썬 target lang : 기계어)

자 근데!!!
프로그래밍 C언어를 포함한 대부분의 프로그래밍 언어는 컴파일러(Compileer)라는 걸 이용합니다
C 용 컴파일러를 설치해서 -> 사람이 작성한 C언어를 compiler를 이용해서 컴파일하는(compile-time, build)
-> 결과가 실행파일(.exe) -> 실행파일을 실행해요 (런타임, run-time)

동적할당 하는게 인스턴스화 (instantiate) -> 런타임때 내가 만든 객체를 그때 생성한다(ex - npc가 젠된다)
"""



def measure_hight():
    pass

measure_hight()

my_car = Car()  #인스턴스화 객체를 부여(역할을 부여? 소환한다? 호출한다?) ## 메모리 공간에 car1 이라는 값으로 저장되요
your_car = Car()    #동적할당, 객체를 호출, 메모리에 만들어 놓는다 ## 메모리 공간에 car2 이라는 값으로 저장되요
his_car = Car()     ## 메모리 공간에 car3 이라는 값으로 저장되요
her_car = Car()     ## 메모리 공간에 car4 이라는 값으로 저장되요

