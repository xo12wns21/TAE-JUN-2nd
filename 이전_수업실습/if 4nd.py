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


# hour = int(input("시간: (0-23): "))
# helmet = input("헬멧? (y/n): ")
# risk = int(input("위험점수: "))

# if 9 <= hour < 18:
#     factor = 1.0
# elif 18 <= hour < 22:
#     factor = 1.2
# else:
#     factor = 1.5

# adjusted = risk * factor

# if not helmet:
#     print("거부: 헬멧 미착용")
# elif adjusted >= 80:
#     print(f"거부: 보정 점수 {adjusted:.1f}")
# elif adjusted >= 60:
#     print(f"조건부 허가: 감독자 동행 {adjusted:.1f}")
# else:
#     print(f"허가: 들어오세요. {adjusted:.1f}")


# 12/ 03 반복문 실습 : 같은 코드 n번 실행하는 반복문 for(대부분), while 구구단 만들기

# workers = ["김안전", "이작업", "박관리"]

#for worker(변수) in workers(컬렉션):
#    print(f"{worker} 점검 중 ...") - 김안전 점검 중..., 이작업 점검 중..., 박관리 점검 중...

# for ch(변수) in "CAM01":
#     print(ch) - C, A, M, 0, 1 차례로 출력됨

# range(시작, 끝, 증가값) range(5) - 0, 1, 2, 3, 4 출력됨 = list(range(0,5,1))

# for i in range(3):
#     print(f"{i}번째") - 0번째, 1번째, 2번째 출력됨

# for a in range(0,5,2):
#     print(a) - 0, 2, 4 출력됨

# list - 숫자만 나오는 range [] 만들어줌. list(range(처음,끝,증가값))
# print(list(range(0,30,3))) - [0, 3, 6, 9, 12, 15, 18, 21, 24, 27] 출력됨


# workers = ["김안전", "이작업", "박관리"]

# for a in workers:
#     print(f"{a} 점검 중 ...")


# for B in range(1,4):
#     print(f"작업자 {B}번 입장")

# for i in "CAM07":
#      print(i)

# for i in "박태준":
    #  print(i)

# workers = ["김안전", "이작업", "박관리", "정안전"]
# scores = [78, 65, 92, 45]

# # (1) 명단을 하나씩 순회
# for worker in workers:
#     print(f"{worker} 점검 중...")

# # (2) 번호(i)로 두 명단을 함께 : 같은 번호 = 같은 사람
# for i in range(len(workers)):
#     print(f"{workers[i]}: {scores[i]}점")

# # (3) range로 N명 시뮬레이션
# for n in range(1,4):
#     print(f"작업자 {n}번 입장")

# # (4) 문자열 순회 : 카메라 ID를 한 글자씩
# for ch in "CAM07":
#     print(ch, end=" ") - end=" " "박태준"이었다면 박 태 준 sep = "*" 박*태*준*


# count = 0
# while count < 5: - while 조건(참이면 계속 나옴)
#     print(f"카운터: {count}") 
#     count += 1 - <핵심> 조건 변수 갱신 필수!!!!

# score = -1 
# while score < 0 or score > 100:
#     score = int(input("점수: "))
# print(f"점수: {score}")

# print("구구단 만들기")
# for i in range(2,10):
#     print(f"{i}단")
#     for j in range(1,10):
#         print(f"{i} * {j} = {i*j}")
#     print("-"*10)


# count = 0
# while count < 5:
#     print(f"알림 #{count + 1}")
#     count += 1

# # (2) 조건을 만족할 때까지 : 누적 100 이상이 될 때까지 25씩
# total = 0
# while total < 100:
#     total += 25
#     print(f"누적 {total}")

# # (3) 카운트다운
# sec = 3
# while sec >= 0:
#     print(f"대피 {sec}초 전")
#     sec -= 1
# print("대피 시작")

#while True 무한 루프 : 영원히 반복하는 무한 루프를 만들고 브레이크로 종료

# exit_cmds = ["q", "quit", "종료"]
# total = 0

# while True:
#     cmd = input("위험 점수 입력 (q로 종료): ").strip().lower()
#     if cmd in exit_cmds:
#         print("종료")
#         break
#     elif not cmd:              # 빈 입력은 무시하고 다시 묻기
#         continue                # 다시 진행
#     total += int(cmd)
#     print(f"입력 {cmd}점, 누적 {total}점")

# print(f"최종 누적 {total}점")

# break - 반복문 즉시 종료, continue - 현재 반복만

# for a in [1, 2, 3, 4, 5]:
#     if a > 4:
#         break
#     print(a)

# for b in [1, 2, 3, 4, 5]:
#     if b % 2 == 0: # 짝수일 때 건너뛰기
#         continue
#     print(b)


# events = ["정상 09:00", "정상 09:15", "치명적 위험 09:30", "정상 09:45"]

# # (1) 이벤트 검사 + break
# for event in events:
#     print(f"검사: {event}")
#     if "치명적" in event:
#         print("🚨 즉시 중단 - 관제실 호출")
#         break

# # (2) 임계값을 넘는 첫 점수에서 멈추기
# scores = [30, 45, 82, 50, 95]
# for s in scores:
#     if s >= 80:
#         print(f"첫 위험 점수 {s} 발견")
#         break
#     print(f"{s}점 정상")

# logs = ["09:00 정상", "", "09:15 위험", "   ", "09:30 정상"]

# # (1) 빈 줄 건너뛰기
# for log in logs:
#     if not log.strip():
#         continue              # 빈 줄이면 아래를 건너뛰고 다음 줄로
#     print(f"처리: {log}")

# # (2) 주석 줄(#으로 시작) 건너뛰기
# config_lines = ["# 카메라 설정", "CAM01=ON", "# 끈 카메라", "CAM02=OFF"]
# for line in config_lines:
#     if line[0] == "#":
#         continue
#     print(f"설정: {line}")

# # (3) 무효 점수(0~100 밖) 건너뛰기
# scores = [78, -1, 92, 150, 45]
# for s in scores:
#     if not (0 <= s <= 100):
#         continue
#     print(f"유효 점수 {s}")

# 12/3 오전 - for, while, while Ture, break, continue

#중첩 반복문

# cameras = ["CAM01", "CAM02", "CAM03"]
# workers = ["김안전", "이작업"]

# for cam in cameras:
#     for worker in workers:
#     print(f"{cam} - {worker}")

# for dan in range(1,10):
#     for i in range(1,10):
#         print(f"{dan} * {i} = {dan*i}")
#     print("-"*10) - 이건 멋을 위해 나옴


# cameras = ["CAM01", "CAM02", "CAM03"]
# workers = ["김안전", "이작업", "박관리", "정안전"]

# # (1) 카메라 × 작업자 매트릭스
# total = 0
# for cam in cameras:
#     print(f"[{cam}]")
#     for w in workers:
#         total += 1
#         print(f"  → {w}")
# print(f"총 {total}건 ({len(cameras)} × {len(workers)})")

# # (2) 시간대 × 카메라 점검표 - f"{}" 소수, d(정수) 만들어줌
# for hour in range(9, 12):
#     line = f"{hour:02d}시 |"
#     for cam in cameras:
#         line += f" {cam} ✓"
#     print(line) 

# 12/3 오전 - for, while, while Ture, break, continue

#중첩 반복문

#cameras = ["CAM01", "CAM02", "CAM03"]
#workers = ["김안전", "이작업"]

#반복문 안의 조건문 for +if 

# scores = [30, 40, 50 ,60 ,70]
# total = 0 - 총합계
# count = 0 - 60점 이상 학생 수
# for s in scores:
#     total += s
#     if s >= 60:
#         count += 1
# print(f"60점 이상: {count}명")
# print(f"평균: {total/len(scores):.1f}")

#enumerate 인덱스[0,1,2]와 값을 함께 가져옴
#  workers = ["김안전", "이작업", "박관리", "정안전"]
# # for i, name(값이 2개로 나옴) in enumerate(workers):
# #     print(f"{i} {name}")

# for i, name in enumerate(workers, start=1):
#     print(f"{i} {name}")

# workers = ["김안전", "이작업", "박관리", "정안전", "최작업"]

# # (1) 번호 매기기
# for i, name in enumerate(workers, start=1):
#     print(f"{i}번 작업자: {name}")

# # (2) 진행 표시 [1/5]
# for i, name in enumerate(workers, start=1):
#     print(f"[{i}/{len(workers)}] {name} 점검 중...")

# # (3) 첫 번째와 마지막만 다르게
# for i, name in enumerate(workers, start=1):
#     if i == 1:
#         print(f"{name} - 첫 점검")
#     elif i == len(workers):
#         print(f"{name} - 마지막 점검")

# zip 함수(컬렉션A, 컬렉션B) - 두 컬렉션의 같은 인덱스끼리 묶어줌(튜플쌍)

# workers = ["김안전", "이작업", "박관리", "정안전", "최작업"]  #리스트[수정가능], 튜플(수정 불가)
# scores = [78, 65, 92, 45, 80]

# for name, score in zip(workers, scores):
#     print(f"{name}: {score}점")

# for i, (name, score) in enumerate(zip(workers, scores),1):
#     print(f"{i}번 작업자: {name} - {score}점")

# workers = ["김안전", "이작업", "박관리"]
# times = ["09:00", "09:15", "09:30"]
# ppe = [True, False, True]

# # (1) 두 명단 zip
# for name, time in zip(workers, times):
#     print(f"{time} {name} 입장")

# # (2) 세 명단 zip + 조건
# for name, time, p in zip(workers, times, ppe):
#     mark = "✓" if p else "✗"
#     print(f"{mark} {time} {name}")

# # (3) enumerate + zip : 괄호로 묶어서 받는다
# for i, (name, time) in enumerate(zip(workers, times), start=1):
#     print(f"{i}. {name} {time}")
# for cam in events:
#     if cam == "CAM01":
#         c1 += 1
#     elif cam == "CAM02":

#         c2 += 1
#     elif cam == "CAM03":
#         c3 += 1
# print(f"CAM01:{c1} CAM02:{c2} CAM03:{c3}")

# if c1 >= c2 and c1 >= c3:
#     print("최대발생: CAM01")
# elif c2 >= c1 and c2 >= c3:
#     print("최대발생: CAM02")
# else:
#     print("최대발생: CAM03")

# total = c1 + c2 + c3

# late_night = 0  
# morning = 0    
# regular = 0     
# night = 0        

# for hour in range(24):
    
#     if hour <= 5:
#         status, limit = "🌙 심야", 50
#         late_night += 1
#     elif hour <= 8:          # 6, 7, 8
#         status, limit = "🌅 아침 점검", 60
#         morning += 1
#     elif hour <= 17:         # 9 ~ 17
#         status, limit = "⭐ 정규 작업", 70
#         regular += 1
#     else:                    # 18 ~ 23
#         status, limit = "🌃 야간", 60
#         night += 1

#     print(f"{hour:02d}:00 {status} (경보 기준 {limit}점)")

# print(f"심야 {late_night}h, 아침 {morning}h, 정규 {regular}h, 야간 {night}h")

# times = ["09:00", "10:00", "11:00", "12:00", "13:00"]
# scores = [25, 35, 78, 45, 82]
# total = 0
# max_score = scores[0]
# max_time = times[0]
# for t, s in zip(times, scores):
#     total += s
#     if s > max_score:
#         max_score = s
#         max_time = t
# avg = total / len(scores)
# print(f"합계 {total}, 평균 {avg:.1f}")
# print(f"최고 {max_score}점 ({max_time})")
# for t, s in zip(times, scores):
#     if s >= 70:
#         print(f"⚠ {t} {s}점")


# 슬라이드 9. 실습 - in으로 명단 검색하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 이름을 입력받아 등록 명단에 있으면 "✓ 이름: 등록", 없으면 "✗ 이름: 미등록"
#   ② CAM03이 활성 카메라 목록에 없으면 "⚠️ CAM03 꺼져 있음"
#   ③ 들어온 이벤트 중 위험 키워드 목록에 있는 것만 "⚠️ 이벤트" 출력
#
#   확인: 김안전 / 홍길동 두 번 실행, ③은 낙상감지·PPE미착용 2건

# registered = ["김안전", "이작업", "박관리"]
# active_cams = ["CAM01", "CAM02", "CAM04"]
# danger_kw = ["위험감지", "낙상감지", "PPE미착용"]

# # (2) 작업자 등록 여부
# target = input("이름: ").strip()
# if target in registered:
#     print(f"✓ {target}: 등록")
# else:
#     print(f"✗ {target}: 미등록")

# # (3) 카메라 활성 여부
# cam = "CAM03"
# if cam not in active_cams:
#     print(f"⚠️ {cam} 꺼져 있음")

# # (4) 들어온 이벤트 일괄 분류
# incoming_events = ["정상", "낙상감지", "정상", "PPE미착용"]
# for e in incoming_events:
#     if e in danger_kw:
#         print(f"⚠️ {e}")

# append(값) - 끝에 한 개 추가-가장 자주 사용, 시간순 누적
# insert(인덱스, 값) - 중간에 추가
# reverse() - 뒤집기
#sort() - 정렬
#strip() - 공백 제거
# queue.append("09:15 CAM02")
# print(queue)

# queue = ["09:00 CAM01", "09:15 CAM02", "09:30 CAM03"]
# queue.append("09:45 CAM04")
# queue.append("09:50 CAM05")
# print(queue)

