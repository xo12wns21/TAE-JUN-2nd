# ■ 문제  이벤트 40건을 구역 설정으로 판정해 저장하고, 신뢰도 기준을 낮춰 다시 판정해 비교하라.
# ■ 데이터  data/config.json (구역별 risk, min_confidence), data/standard_events.csv
# ■ 판정 규칙 (위에서부터)
#    설정 없는 구역 → 설정없음 / 신뢰도 < 구역 기준 → 보류
#    구역 위험도 상 + 심각도 상 → 즉시경보 / 나머지 → 기록
# ■ 만들 함수  load_config, load_events(신뢰도 float), decide(event, config), run(events, config) → 판정별 건수
# ■ 저장  판정 칸을 더해 events/decisions.csv
# ■ 실험  A구역 기준 0.7, D구역 0.75로 낮춰 다시 run → 판정별 "전 → 후" 비교
# ■ 출력 예
#    즉시경보: 5건 → 7건 / 보류: 15건 → 7건
# ■ 보고  기준을 낮추면 무엇이 늘고 어떤 위험이 생기는지 주석 2줄로 적는다

# import csv, json, os
# CONFIG = "data/config.json"
# EVENTS = "data/standard_events.csv"

# #여기에 코드를 작성해주세요.
# def load_config(path):
#     with open(path, "r", encoding="utf-8") as f:
#         return json.load(f)

# #이벤트 1건, 설정
# #판정 문자열 1개
# def load_events(path):
#     with open(path, "r", encoding="utf-8") as f:
#         rows = list(csv.DictReader(f))
#     for r in rows:
#         r["신뢰도"] = float(r["신뢰도"])
#     return rows

# #이벤트 전체, 설정
# #판정별 건수 딕셔너리
# def decide(event, config):
#     info = config["zones"].get(event["위치"])
#     if info is None:
#         return "설정없음"
#     if event["신뢰도"] < info["min_confidence"]:
#         return "보류"
#     if info["risk"] == "상" and event["심각도"] == "상":
#         return "즉시경보"
#     return "기록"


# def run(events, config):
#     counts = {"설정없음": 0, "보류": 0, "즉시경보": 0, "기록": 0}
#     for e in events:
#         e["판정"] = decide(e, config)
#         counts[e["판정"]] += 1
#     return counts

# events = load_events(EVENTS)
# config = load_config(CONFIG)
# before = run(events, config)

# os.makedirs("events", exist_ok=True)
# with open("events/decisions.csv", "w", encoding="utf-8", newline="") as f:
#     fields = list(events[0].keys())
#     writer = csv.DictWriter(f, fieldnames=fields)
#     writer.writeheader()
#     writer.writerows(events)

# config["zones"]["A구역"]["min_confidence"] = 0.7
# config["zones"]["D구역"]["min_confidence"] = 0.75
# after = run(events, config)

# print(f"즉시경보: {before['즉시경보']}건 → {after['즉시경보']}건 / 보류: {before['보류']}건 → {after['보류']}건")
# print(f"기록: {before['기록']}건 → {after['기록']}건 / 설정없음: {before['설정없음']}건 → {after['설정없음']}건")

