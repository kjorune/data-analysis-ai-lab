



### 1. 주제 정의
plan = "pet_care_one_day"

### 2. 행위자 정의
owner = "me"
pet = "puppy"
animal_doctor = "animal_doctor"

### 3. 행동 정의하기
## 오전 행동
## 나 오전 행동
ad_feed = "오전 사료주기"
ad_watering = "오전 물주기"
ad_harness = "강아지 하네스 입히기"
ad_prepare_walk = "배변봉투 챙기기"
ad_dogwalk = "산책하기"
ad_waiting = "기다리기"
ad_potty = "야외배변 시키기"
ad_potty_bag = "강아지 배변 챙기기"
ad_potty_trash = "강아지 배변 버리기"
ad_pick_toys = "놀이기구 선정하기"
ad_play_frisbee = "원반 던지기"
ad_play_fetching_ball = "공 던지기"
ad_snacks_milk = "강아지 우유주기"
ad_snacks_jerk = "강아지 육포주기"
ad_snacks_bone = "강아지 뼈다귀주기"
ad_teasing = "놀리기"
ad_bited = "물리기"
ad_smoothe = "달래주기"

## 강아지 오전 행동
pad_eat = "밥먹기"
pad_drink = "물마시기"
pad_harness = "하네스 입혀지기"
pad_prepare_walk = "산책 준비하는 주인 기다리기"
pad_walk = "산책하기"
pad_sniffing = "냄새맡기"
pad_marking = "마킹하기"
pad_potty = "야외배변하기"
pad_frisbee = "원반 물어오기"
pad_fetching_ball = "공 물어오기"
pad_snacks_milk = "강아지 우유먹기"
pad_snacks_jerk = "강아지 육포먹기"
pad_snacks_bone = "강아지 뼈다귀먹기"
pad_teased = "놀림받기"
pad_biting = "주인 물기"
pad_smoothed = "위로받기"

## 오후 행동

## 나 오후 행동
an_clinic = "강아지 동물병원 데려가기"
an_clinic_check_in = "동물병원 접수하기"
an_clinic_attention = "강아지 진료받기"
an_clinic_payment = "동물병원 결제하기"
an_clinic_talking = "강아지 상담하기"
an_come_back_home = "강아지 데려오기"
an_wiping_paws = "강아지 발 닦아주기"
an_decide_training = "강아지 훈련 정하기"
an_training_nose = "강아지 코 훈련하기"
an_training_play_dead = "강아지 빵 훈련하기"
an_feed = "오후 사료주기"
an_watering = "오후 물주기"
an_supplement = "강아지 영양제 먹이기"
an_medicine = "강아지 약 먹이기"
an_showering = "강아지 씻기기"
an_drying = "강아지 털말리기"
an_grooming = "강아지 털 빗기기"
an_nails = "강아지 발톱자르기"
an_sleep = "강아지 재우기"

## 강아지 오후 행동
pan_clinic = "동물병원 가기"
pan_clinic_attention = "강아지 진료받기"
pan_clinic_waiting = "주인 동물병원 결제 기다리기"
pan_come_back_home = "주인과 집에 오기"
pan_wiping_paws = "발 닦아주는거 기다리기"
pan_training_nose = "코 훈련하기"
pan_training_play_dead = "빵 훈련하기"
pan_supplement = "영양제 먹기"
pan_eat = "오후 사료 먹기"
pan_drink = "오후 물 마시기"
pan_medicine = "약 먹기"
pan_showering = "씻겨지기"
pan_drying = "털 말려지기"
pan_grooming = "털 빗겨지기"
pan_nails = "발톱 잘라지기"
pan_sleep = "잠자기"

## 수의사 행동
adan_check_in = "진료 접수받기"
adan_clinic_cunsultation = "강아지 진료하기"
adan_prescribe = "강아지 처방하기"
adan_payment = "계산하기"
adan_talking = "주인과 대화하기"


### 4. 도구, 장소 정의하기
feed_stuff = "사료"
water = "물"
frisbee = "원반"
ball = "공"
bone = "강아지 뼈다귀"
milk = "강아지 밀크"
jerk = "강아지 육포"
harness = "강아지 하네스"
tisue = "강아지 물티슈"
potty_bag = "강아지 배변봉투"
clipper = "강아지 발톱깍이"
brush = "강아지 빗"
supplement = "강아지 영양제"
clinic_fee = "동물병원 진료비"
clinic_receipt = "동물병원 영수증"
clinic_medicine = "강아지 약"
park = "공원"
clinic = "동물병원"

### 5. 행위를 함수로 정의하기

# 나 오전 행동
def care(ad_feed, ad_watering):
    """오전 케어"""
    # 사료와 물을 준다
    return ad_feed, ad_watering
def go_walk(ad_harness, ad_prepare_walk, ad_dogwalk, ad_waiting, park):
    """강아지와 산책하기"""
    # 하네스를 입힌다
    # 배변봉투를 준비한다
    # 공원에 도착한다
    # 강아지와 산책한다
    # 강아지를 기다린다
    return ad_dogwalk
def potty(ad_potty, ad_potty_bag, ad_potty_trash):
    """강아지 야외배변 시키기"""
    # 강아지 야외배변 시키기
    # 강아지 배변 챙기기
    # 강아지 배변 버리기
    return "강아지 야외배변"
def play_pet(ad_pick_toy, ad_play_frisbee, ad_play_fetching_ball):
    """강아지 놀아주기"""
    # 강아지 놀이 기구 선정
    # 강아지 원반 던지기
    # 강아지 공 던지기
    return "강아지 놀아주기"
def snack(ad_snacks_milk, ad_snacks_bone, ad_snacks_jerk):
    """강아지 간식주기"""
    # 강아지 우유 주기
    # 강아지 뼈다귀 주기
    # 강아지 육포 주기
    return "강아지 간식주기"
def teasing(ad_teasing, ad_bited, ad_smoothe):
    """강아지 놀리기"""
    # 강아지 놀리기
    # 강아지에게 물리기
    # 강아지 달래주기
    return ad_teasing

# 강아지 오전 행동
def p_cared(pad_eat, pad_drink):
    """오전 케어 받기"""
    # 사료 먹기
    # 물 먹기
    return pad_eat, pad_drink
def p_go_walk(pad_harness, pad_prepare_walk, park, pad_walk, pad_sniffing, pad_marking):
    """오전 산책하기"""
    # 하네스 입혀지기
    # 산책 준비하는 주인 기다리기
    # 공원 도착
    # 산책하기
    # 냄새맡기
    # 마킹하기 
    return "산책하기"
def p_potty(pad_potty):
    """야외배변하기"""
    # 야외배변하기
    return 
def p_play(pad_frisbee, pad_fetching_ball):
    """주인과 놀기"""
    # 원반 물어오기
    # 공 물어오기
    return "주인과 놀기"
def p_snack(pad_snacks_milk, pad_snacks_jerk, pad_snacks_bone):
    """간식 먹기"""
    # 강아지 우유 마시기
    # 강아지 육포 먹기
    # 강아지 뼈다귀 먹기
    return "간식 먹기"
def p_teasing(pad_teased, pad_biting, pad_smoothed):
    """놀림 받기"""
    # 놀림 받기
    # 주인 물기
    # 위로 받기
    return pad_teased

### 오후 행동
## 나 오후 행동
def go_clinic(an_clinic, an_clinic_check_in, an_clinic_attention, an_clinic_payment, an_clinic_talking, an_come_back_home):
    """강아지 동물병원 가기"""
    # 강아지 동물병원 데려가기
    # 동물병원 접수하기
    # 강아지 진료받기
    # 동물병원 결제하기
    # 강아지 상담하기
    # 강아지 데려오기
    return "강아지 동물병원 다녀오기"
def training(an_wiping_paws, an_decide_training, an_training_nose, an_training_play_dead):
    """강아지 훈련시키기"""
    # 강아지 발 닦아주기
    # 강아지 훈련 정하기
    # 강아지 코 훈련하기
    # 강아지 빵 훈련하기
    return "강아지 훈련하기"
def an_care(an_feed, an_watering, an_supplement, an_medicine, an_showering, an_drying, an_grooming, an_nails, an_sleep):
    """강아지 오후 케어"""
    # 강아지 오후 사료주기
    # 강아지 오후 물주기
    # 강아지 영양제 먹이기
    # 강아지 약 먹이기
    # 강아지 샤워시키기
    # 강아지 털 말리기
    # 강아지 털 빗기
    # 강아지 발톱자르기
    # 강아지 재우기
    return an_sleep

## 강아지 오후 행동
def pan_go_clinic(pan_clinic, pan_clinic_attention, pan_clinic_waiting, pan_come_back_home):
    """동물병원 가기"""
    # 동물병원 가기
    # 진료받기
    # 주인 기다리기
    # 집으로 돌아가기
    return "동물병원 다녀오기"
def pan_training(pan_wiping_paws, pan_training_nose, pan_training_play_dead):
    """훈련 받기"""
    # 발 닦아주는거 기다리기
    # 코 훈련하기
    # 빵 훈련하기
    return "훈련하기"
def pan_cared(pan_eat, pan_drink, pan_supplement, pan_medicine, pan_showering, pan_drying, pan_grooming, pan_nails, pan_sleep):
    """오후 케어 받기"""
    # 오후 사료 먹기
    # 오후 물 먹기
    # 영양제 먹기
    # 약 먹기
    # 씻겨지기
    # 털 말려지기
    # 털 빗겨지기
    # 발톱 잘려지기
    # 잠자기
    return  pan_sleep
    
## 수의사 행동
def adan_action(adan_check_in, adan_clinic_consultation, adan_prescribe, adan_payment, adan_talking):
    """수의사 행동"""
    # 진료 접수받기
    # 강아지 진료하기
    # 강아지 처방하기
    # 계산하기
    # 주인과 상담하기
    return "강아지 진료보기"

### 함수를 순서대로 호출

# 1) 오전 케어를 한다
def_care = ad_feed, ad_watering
p_cared = pad_eat, pad_drink
## 강아지 사료와 물을 준다.
## 강아지 : 사료와 물을 먹는다.

# 2) 강아지랑 산책하기
go_walk = ad_harness, ad_prepare_walk, park
## 하네스를 입힌다, 배변봉투를 준비한다
p_go_walk = pad_harness, pad_prepare_walk
## 강아지 : 하네스 입혀지기, 산책 준비하는 주인 기다리기

go_walk = ad_dogwalk
p_go_walk = pad_walk
go_walk = park
p_go_walk = park
## 강아지와 산책한다, 공원에 도착한다

go_walk = ad_waiting
## 강아지 기다리기
p_go_walk = pad_sniffing, pad_marking
## 강아지 : 냄새 맡기, 마킹하기


# 3) 야외배변 시키기
potty = ad_potty, 
## 야외배변 시키기, 
p_potty = pad_potty
## 강아지 : 야외배변 하기
potty = ad_potty_bag
potty = ad_potty_trash
## 강아지 배변 챙기기, 강아지 배변 버리기

# 4) 강아지 놀아주기
play_pet = ad_pick_toys
## 강아지 놀이 기구 선정
play_pet = ad_play_frisbee or ad_play_fetching_ball
## 강아지 원반 던지기, 강아지 공 던지기
p_play = pad_frisbee or pad_fetching_ball
## 강아지 : 원반 물어오기, 공 물어오기

# 5) 간식 주기
snack = ad_snacks_milk or  ad_snacks_jerk or ad_snacks_bone
## 강아지 간식주기
## 강아지 우유 주기, 강아지 육포 주기, 강아지 뼈다귀 주기
p_snack = pad_snacks_milk or pad_snacks_jerk or pad_snacks_bone
## 강아지 : 강아지 우유 마시기, 강아지 육포 먹기, 강아지 뼈다귀 먹기

# 6) 강아지 놀리기
teasing = ad_teasing
## 강아지 놀리기
p_teasing = pad_teased
## 강아지 : 놀림받기
p_teasing = pad_biting
## 강아지 : 주인 물기
teasing = ad_bited
## 강아지에게 물리기
teasing = ad_smoothe
## 강아지 달래주기
p_teasing = pad_smoothed
## 강아지 : 위로 받기

# 7) 동물병원 가기
go_clinic = an_clinic, an_clinic_check_in
## 강아지 동물병원 데려가기, 동물병원 접수하기
pan_go_clinic = pan_clinic
## 강아지 : 동물병원 가기
adan_action = adan_check_in
## 수의사 : 진료 접수받기

go_clinic = an_clinic_attention
## 강아지 진료받기
pan_go_clinic = pan_clinic_attention
## 강아지 : 진료받기
adan_action = adan_clinic_cunsultation
## 수의사 : 강아지 진료하기

go_clinic =  an_clinic_payment, an_clinic_talking,
## 동물병원 결제하기
## 강아지 상담하기
pan_go_clinic = pan_clinic_waiting
## 강아지 : 주인 기다리기
adan_action = adan_prescribe, adan_payment, adan_talking
## 수의사 : 강아지 처방하기, 게산하기, 주인과 상담하기

go_clinic = an_come_back_home
## 강아지 데려오기
pan_go_clinic = pan_come_back_home
## 강아지 : 집으로 돌아오기

# 8) 훈련시키기
training = an_wiping_paws, an_decide_training
## 강아지 발 닦아주기, 강아지 훈련 정하기
pan_training = pan_wiping_paws, 
## 강아지 : 발 닦아주는거 기다리기
training = an_training_nose or an_training_play_dead
## 강아지 코 훈련하기, 강아지 빵 훈련하기
pan_training = pan_training_nose or pan_training_play_dead
## 강아지 : 코 훈련하기, 빵 훈련하기

# 9) 오후 케어
an_care = an_feed, an_watering, an_supplement, an_medicine
## 강아지 오후 사료주기, 강아지 오후 물주기, 강아지 영양제 먹이기, 강아지 약 먹이기
pan_cared = pan_eat, pan_drink, pan_supplement, pan_medicine
## 강아지 : 오후 사료 먹기, 오후 물 먹기, 영양제 먹기, 약 먹기

an_care = an_showering, an_drying, an_grooming, an_nails, an_sleep
## 강아지 샤워시키기, 강아지 털 말리기, 강아지 털 빗기, 강아지 발톱자르기, 강아지 재우기
pan_cared = pan_showering, pan_drying, pan_grooming, pan_nails, pan_sleep
## 강아지 : 씻겨지기, 털 말려지기, 털 빗겨지기, 발톱 잘려지기, 잠자기

print("오늘 하루도 잘 보냈다")
