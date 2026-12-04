zone = ((100, 100), (300, 100), (300, 250), (100, 250))
positions = [("김안전", 180, 200), ("이작업", 350, 120), ("박관리", 120, 240)]

positions.append(("정안전", 250, 90))

x1, y1 = zone[0]
x2, y2 = zone[2]

inside = []
for name, x, y in positions:
    if x1 <= x <= x2 and y1 <= y <= y2:
        inside.append(name)
        print(f"⚠️ {name} ({x}, {y}) 위험구역 안")
    else:
        print(f"   {name} ({x}, {y}) 구역 밖")

inside = sorted(inside)
print(f"구역 안 {len(inside)}명: {inside}")
