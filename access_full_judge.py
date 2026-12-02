# access_full_judge.py
# 목표: 오늘 배운 조건문 패턴을 모아 출입을 종합 판정한다.
# 거부 우선순위: 미등록 → 야간 금지 → 출입증 → PPE → 고위험

# allowed = ["김안전", "이작업", "박관리"]

# name = input("이름: ").strip()
# hour = int(input("시각 (0-23): "))
# has_id_card = input("출입증? (y/n): ").strip().lower() == "y"
# helmet = input("헬멧? (y/n): ").strip().lower() == "y"
# vest = input("조끼? (y/n): ").strip().lower() == "y"
# risk_score = int(input("위험 점수: "))

# denial = None

# if name not in allowed:
#     denial = "미등록"
# elif not (6 <= hour < 22):
#     denial = "야간 금지"
# elif not has_id_card:
#     denial = "출입증 없음으로 인한 거부"
# elif not (helmet and vest):
#     denial = "헬멧 및 조끼 미착용"
# elif risk_score >= 80:
#     denial = "위험 점수 초과로 인한 거부"

# all = f"출입 거부 - {denial}" if denial is not None else "출입 허가"
# print(all)



#helmet_judge.py

name = input("작업자 이름: ").strip()
helmet = input("안전모 착용? (y/n): ").strip().lower() == "y"
zone = input("작업 구역: ").strip()
high_zone = ["고소작업장", "크레인 하부"]

if not name:
    print("존재하지 않는 사용자")
elif helmet:
    print(f"{name} 착용 - 진입 허용")
elif zone in high_zone:
    print(f"{name} 고위험 구역 진입")
else:
    print(f"{name} 안전모 미착용")