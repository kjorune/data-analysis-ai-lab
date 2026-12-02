어떤걸 리스트로 만들지
어떤걸 딕셔너리로 만들지[key 값을 잡을지] -> key value like table

data_structure.py 는 ???

def 정의하고
return이 없으면
print(type())을 하면 type이 None이 나옴 -> return을 안주면 none, 다른 언어이면 error가 나와야 정상이지만 python은 타입을 자유롭게
바꿀수 있기 때문에 return 값이 없는 None으로 반환함.

리스트와 딕셔너리로 만들 부분을 정해보기

list: 오전 행동, 오후 행동, 동물병원 절차
dictionary: 준비물 종류, 시간대별 일정, 행위자별 행동

과제 two types

list, dictionary 만들기
quiz

if, else, elif, for, while, switch 어떤 코드를 제어하는 제어문

for in에서는
변수를 초기화하고 안에서 사용함

for 변수 in 반복할_데이터:
    실행할_코드

for sales(변수) in daily_sales(리스트):
	print(f"매출 {sales:,}원"

rewards = [10, 20, 30, 40, 50]

## 위의 2개 리스트를 이용해서
## 가격이 높은 (daily_sales) 수록 낮은 리워드값을 곱해서
## 합계를 구하기

# my_list = [10, 20, 30, 40, 50]

# def sum_list_numbers(daily_sales) :
#     print(daily_sales)
#     res = sum(my_list)
#     return res
    
# print(sum(daily_sales))

list: 오전 행동
dictionary: 준비물 종류, 시간대별 일정, 행위자별 행동
가장 간단한 과제 형태: daily_schedule과 pet_items 두 개만 만들어도 list와 dictionary를 모두 보여줄 수 있습니다.

        
    # TODO: for로 cart의 상품 키를 하나씩 꺼낸다.
    # TODO: 상품 키가 names에 있는지 if로 확인한다.
    # TODO: names에서 한글 상품명을 찾아 출력한다.
    # TODO: 출력한 상품 수만큼 item_count를 증가시킨다.
