# # work_decision.py
# # 목표: 시간대, 헬멧, 점수로 작업 허가 여부를 나눈다.
# # 9시 이상 18시 미만은 점수를 그대로 쓰고, 그 외 시간은 1.5를 곱한다.
# # 헬멧이 없으면 거부한다. 보정 점수가 80 이상이면 거부한다.

# hour = int(input("시각: "))
# helmet = input("헬멧? ") == "y"
# risk = int(input("점수: "))

# factor = 1.0 if 9 <= hour < 18 else 1.5
# adjusted = risk * factor

# if not helmet:
#     print("거부: PPE")
# elif adjusted >= 80:
#     print(f"거부: {adjusted:.0f}")
# else:
#     print(f"허가 ({adjusted:.0f})")
