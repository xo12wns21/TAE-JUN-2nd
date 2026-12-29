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


def parse_line(line):
    parts = line.strip().split()
    return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],
            "유형": parts[4], "신뢰도": float(parts[5])}

def parse_file(path):
    events, bad = [], []
    num = 0
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            num += 1
            if line.startswith("WARN") or line.startswith("#"):
                continue
            try:
                events.append(parse_line(line))
            except ValueError:
                bad.append(num)
    return events, bad

events, bad = parse_file("data/control_log.txt")
print("처리", len(events), "건 / 깨진 줄 번호:", bad)

levels = {}
for e in events:
    levels[e["수준"]] = levels.get(e["수준"], 0) + 1
print("수준별:", levels)
rate = len(events) / (len(events) + len(bad)) * 100
print(f"처리율: {rate:.0f}%")