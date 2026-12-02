# access_judge.py
# 목표: 이름, 출입증, 시각을 받아 출입을 허가하거나 거부한다.
# 거부 우선순위: 미등록 → 출입증 없음 → 야간

allowed = ["김안전", "이작업", "박관리"]

name = input("이름: ").strip()
has_id = input("출입증? (y/n): ")
hour = int(input("시각 (0-23): "))

denial = ""
if name not in allowed:
    denial = "미등록"
elif not has_id == "n":
    denial = "출입증 없음"
elif not (6 <= hour < 22):
    denial = "풀입 가능 시간 아님"

if denial:
    print(f"출입 거부 - {denial}")
else:
    print(f"출입 허가")
