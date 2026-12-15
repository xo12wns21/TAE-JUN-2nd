# import json
# with open("data/config.json", "r", encoding="utf-8") as f:
#     config = json.load(f)
# print("현장:", config["site"])

# # (1) 구역별 이름·위험도·카메라 수
# for zone, info in config["zones"].items():
#     print(f"{zone} {info['name']} 위험도 {info['risk']} 카메라 {len(info['cameras'])}대")

# # (2) 위험도 "상" 구역의 카메라 모으기
# cams = []
# for zone, info in config["zones"].items():
#     if info["risk"] == "상":
#         cams = cams + info["cameras"]
# print("상 구역 카메라:", cams)

# # (3) 이벤트 신뢰도를 구역 기준과 비교
# events = [("A구역", 0.78), ("B구역", 0.78), ("D구역", 0.90), ("E구역", 0.95)]
# for zone, conf in events:
#     info = config["zones"].get(zone)
#     if info is None:
#         print(f"{zone}: 설정 없음")
#     elif conf >= info["min_confidence"]:
#         print(f"{zone} {conf}: 경보")
#     else:
#         print(f"{zone} {conf}: 보류 (기준 {info['min_confidence']})")

# # (4) 알림 받을 사람
# print("알림:", ", ".join(config["alert"]["notify"]))


# import csv, json, os
# os.makedirs("events", exist_ok=True)

# # (1) CSV → 딕셔너리 리스트 → JSON (신뢰도는 숫자로)
# with open("data/standard_events.csv", "r", encoding="utf-8") as f:
#     rows = list(csv.DictReader(f))
# for r in rows:
#     r["신뢰도"] = float(r["신뢰도"])
# with open("events/standard_events.json", "w", encoding="utf-8") as f:
#     json.dump(rows, f, ensure_ascii=False, indent=2)

# # (2) JSON → CSV (다시 표로)
# with open("events/standard_events.json", "r", encoding="utf-8") as f:
#     data = json.load(f)
# with open("events/back_to.csv", "w", encoding="utf-8", newline="") as f:
#     writer = csv.DictWriter(f, fieldnames=data[0].keys())
#     writer.writeheader()
#     writer.writerows(data)

# # (3) 비교 : 건수, 첫 행, 신뢰도 자료형
# with open("events/back_to.csv", "r", encoding="utf-8") as f:
#     back = list(csv.DictReader(f))
# print("CSV", len(rows), "→ JSON", len(data), "→ CSV", len(back))
# print("첫 행 같은가?", back[0]["발생시각"] == rows[0]["발생시각"])
# print("신뢰도 자료형: JSON", type(data[0]["신뢰도"]), "/ CSV", type(back[0]["신뢰도"]))

# # (4) 파일 크기 비교 (바이트)
# print("크기: CSV", os.path.getsize("data/standard_events.csv"), "/ JSON", os.path.getsize("events/standard_events.json"))

# (1) 로그 한 줄 → 이벤트 딕셔너리
# def parse_line(line):
#     parts = line.split()
#     return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],
#             "유형": parts[4], "신뢰도": float(parts[5])}

# print(parse_line("2026-12-03 09:05:12 WARN A구역 헬멧미착용 0.91\n"))

# # (2) 여러 줄 → 리스트
# lines = ["2026-12-03 09:05:12 WARN A구역 헬멧미착용 0.91",
#          "2026-12-03 09:20:44 INFO B구역 정상 0.99",
#          "2026-12-03 09:33:05 WARN C구역 조끼미착용 0.72"]
# events = [parse_line(l) for l in lines]
# print(len(events), "건")

# # (3) WARN만 "시각 구역 유형"
# for e in events:
#     if e["수준"] == "WARN":
#         print(e["발생시각"], e["위치"], e["유형"])

# # (4) 출입 기록 한 줄 (쉼표 구분) → 딕셔너리
# def parse_access(line):
#     t, wid, zone, direction, helmet, vest = line.split(",")
#     return {"시각": t, "사번": wid, "구역": zone, "방향": direction,
#             "PPE": helmet == "Y" and vest == "Y"}

# print(parse_access("08:10,W004,B구역,IN,Y,N"))

# with open("data/control_log.txt", "r", encoding="utf-8") as f:
#     lines = f.readlines()

# # CASE A : WARN 줄
# warn = [l.strip() for l in lines if "WARN" in l]
# print("A) WARN", len(warn), "줄")

# # CASE B : 특정 유형 (지게차근접) - 시각과 구역만
# forklift = [l for l in lines if "지게차근접" in l]
# print("B) 지게차근접", len(forklift), "줄")
# for l in forklift:
#     print("  ", l.split()[0], l.split()[3])

# # CASE C : D구역 (칸이 4개 이상인 줄만 보고 판단)
# d_zone = []
# for l in lines:
#     p = l.split()
#     if len(p) >= 4 and p[3] == "D구역":
#         d_zone.append(l.strip())
# print("C) D구역", len(d_zone), "줄")

# # CASE D : 날짜로 시작하는 ERROR 줄 → "시각 구역"
# err = [l for l in lines if len(l.split()) >= 2 and " ERROR " in l]
# for l in err:
#     print("D) 장비 오류:", l.split()[1], l.split()[3])

