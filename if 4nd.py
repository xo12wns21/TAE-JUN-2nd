#조건문 - ppe에 대한 조건으로 판단 <if 조건 : 실행할 코드> 조건이 참 - 코드 실행

# score = 75
# if score >=70:
#      print("위험 점수입니다.")
#      print("관제실에 알림 전송")
    

# print("이 줄은 항상 실행")

#ppe_check.py <ppe 착용 여부 판별기>

# hes_helmet = True
# has_vest = False

# if hes_helmet:
#     print("헬멧 착용")

# if has_vest:
#     print("조끼 착용")

# score = int(input("점수: "))
# if score >= 70:
#     print(f"위험 {score}")

# #error_fix.py - 에러 3개를 하나씩 고친다.
# score = 85
# if score >= 70: #: 이게 들어가야 함.
#     print("위험점수")
# if score >= 50:
#     print("주의 점수") #들여쓰기를 해야 함.
# if score == 85:
#     print("85점") # =가 아닌 조건은 ==이 같음 표시임.

#if-else문 else:(뒤에 조건 넣지마 그냥 else: 끝) 로 조건이 거짓일 때 실행할 코드를 지정

# has_helmet = False
# if has_helmet:
#     print("헬멧 착용 - 진입 허용")
# else:
#     print("헬멧 미착용 - 진입 차단")

# 목표: if-else로 점수를 두 그룹(안전/위험)으로 분류한다

# (1) 단순 분류

# score = int(input("위험 점수: "))

# if score >= 70:

#  status = "위험"

# else:

#  status = "안전"

# # (2) 메시지도 변수에 담기

# if score >= 70:

#  action = "즉시 조치 필요"

# else:

#  action = "정상 작동 중"

# print(f"[{status}] 점수 {score} - {action}")

# # (3) PPE 착용 분기

# has_helmet = input("헬멧 착용? (y/n): ") == "y"

# if has_helmet:

#  print("헬멧 착용 - 진입 허용")

# else:

#  print("헬멧 미착용 - 진입 차단")

 #if-elif-else문 elif로 추가 조건을 위해서 아래로 연쇄해 n분기를 만든다 if부터 쓰기 마지막 else:



# # 목표: if-elif-else로 점수를 등급으로 분류하고 등급별 조치를 정한다

# score = int(input("위험 점수: "))

# # (1) 등급 분류 : 큰 기준부터 차례로
# if score >= 90:
#     grade = "매우위험"
# elif score >= 70:
#     grade = "위험"
# elif score >= 50:
#     grade = "주의"
# else:
#     grade = "정상"

# # (2) 등급별 조치
# if grade == "매우위험":
#     action = "작업 중지, 현장 대피"
# elif grade == "정상":
#     action = "관리자 즉시 확인"
# elif grade == "위험":
#     action = "감시 강화"
# else:
#     action = "정상 운영"

# print(f"{score}점 → {grade} / {action}")
# # 경계값 69, 70, 71, 49, 50, 89, 90 을 넣어 보고 결과를 적어 보자

#경계값 테스트 if score < 0: , elif score >100:, else: 마무리



# 목표: 연쇄 비교와 조건 변수로 작업 시간이 적절한지 검증한다

# hour = int(input("시각 (0-23): "))

# # (1) 시간대 분류 : 조건을 이름 있는 변수에 담기
# in_main = 9 <= hour < 18
# in_overtime = 18 <= hour < 22

# if in_main:
#     print("정규 작업")
# elif in_overtime:
#     print("연장 근무")
# else:
#     print("야간/심야")

# # (2) 점수와 함께 검증 : 야간에는 기준을 더 엄격하게
# score = int(input("위험 점수: "))2
# if not in_main and score >= 50:
#     print("근무 시간 외 + 주의 이상 → 작업 보류")
# else:
#     print("작업 가능")

# and(둘 다 참), or(A 또는 B), not(부정), 중첩if문 - 3단계 이상 중첩X

# score = 85

# has_helmet = False

# if score >= 70:
#     if has_helmet:
#         print("헬멧 착용")
#     else:
#         print("헬멧 미착용")
# else:
#     print("정상")

# #평탄화
# if score >= 70 and not has_helmet:
#     print("헬멧 미착용")



# # 목표: 3가지 PPE 착용 여부를 and / or / not 으로 검사한다

# # y를 입력하면 True, 그 외는 False
# h = input("헬멧? (y/n): ").lower() == "y"
# v = input("조끼? (y/n): ").lower() == "y"
# m = input("마스크? (y/n): ").lower() == "y"

# # (1) 모두 착용
# if h and v and m:
#     print("✓ 모든 PPE 착용 - 진입 허용")
# # (2) 하나라도 미착용
# elif not h or not v or not m:
#     print("✗ 미착용 항목 있음 - 진입 차단")

# # (3) 착용 개수 세기 : True는 1, False는 0으로 계산된다
# count = h + v + m
# print(f"착용 {count}/3")
# if count == 0:
#     print("PPE 전혀 없음")

# 진리값 평가 - 빈값: 거짓False, 값True None검사 - is None, is not None, bool() : 참 거짓 구분

#print(bool("홍")) #True
# event = None
# if event is None:
#     print("이벤트 없음")
# else:
#     print("이벤트 있음")

# name = input("이름: ").strip()
# if not name:
#     print("이름을 입력해주세요.")
# else:
#     print(f"안녕하세요, {name}님!")

# allowed = ["박태준", "김정심", "박강준"]
# name = input("이름 : ").strip()

# if name in allowed:
#     print(f"환영합니다, {name}님!")
# else:
#     print("접근 권한이 없습니다.")

# log = "12시 30분 캠01 화재 의심"
# if "화재" in log:
#     print("화재 감지")

# 목표: in 연산자로 작업자 명단·제한 구역·위반 키워드를 검사한다

# allowed = ["김안전", "이작업", "박관리"]
# restricted = ["A동 옥상", "고압설비실"]

# name = input("이름: ").strip()
# zone = input("구역: ").strip()

# # (1)(2) 명단과 구역 검사
# if name not in allowed:
#     print("✗ 미등록 작업자")
# elif zone in restricted:
#     print(f"⚠️ {zone}은 제한 구역 - 별도 허가 필요")
# else:
#     print(f"✓ {name}님 {zone} 진입 허용")

# # (3) 위반 키워드 탐지
# memo = input("현장 메모: ")
# if "화재" in memo or "누출" in memo:
#     print("🚨 긴급 키워드 감지")

#조건부 표현식(삼항연산자) A if 조건 else B : 조건이 참일 때 A, 거짓일 때 B : 2가지로만 되는 것

# score = 82
# has_helmet = True

# status = "위험" if score >= 70 else "정상"
# mark = "v" if has_helmet else "x"
# print(mark)
# print(status)


# 목표: 조건부 표현식으로 if-else를 한 줄로 줄인다

# score = int(input("점수: "))
# has_helmet = Ture

# # (1) 단순 변환
# status = "위험" if score >= 70 else "정상"
# print(f"상태: {status}")

# # (2) f-string 안에서
# print(f"헬멧: {'✓' if has_helmet else '✗'}")

# # (3) 1단까지만! 3갈래 이상은 if-elif 가 읽기 쉽다
# level = "높음" if score >= 70 else "낮음"
# print(f"위험도 {level}")


# 목표: 입력을 비었는지 → 형식 → 범위 순서로 검사한다

# (1) 이름 검증
# name = input("이름: ").strip()
# if not name:
#     print("⚠️ 비어 있음")
# elif len(name) > 10:
#     print(f"⚠️ 너무 김 ({len(name)}자)")
# elif len(name) < 2:
#     print("⚠️ 너무 짧음")
# else:
#     print(f"✓ '{name}' 등록 가능")

# # (2) 카메라 ID 검증 : CAM 으로 시작하는가
# cam = input("카메라 ID: ").strip().upper()
# if cam[0:3] == "CAM":
#     print(f"✓ {cam} 확인")
# else:
#     print("⚠️ CAM으로 시작해야 함")

# # (3) 점수 범위 검증
# score = int(input("점수 (0-100): "))
# if 0 <= score <= 100:
#     print("✓ 정상 범위")
# else:
#     print("⚠️ 범위 밖 입력")


hour = int(input("시간: (0-23): "))
helmet = input("헬멧? (y/n): ")
risk = int(input("위험점수: "))

if 9 <= hour < 18:
    factor = 1.0
elif 18 <= hour < 22:
    factor = 1.2
else:
    factor = 1.5

adjusted = risk * factor

if not helmet:
    print("거부: 헬멧 미착용")
elif adjusted >= 80:
    print(f"거부: 보정 점수 {adjusted:.1f}")
elif adjusted >= 60:
    print(f"조건부 허가: 감독자 동행 {adjusted:.1f}")
else:
    print(f"허가: 들어오세요. {adjusted:.1f}")