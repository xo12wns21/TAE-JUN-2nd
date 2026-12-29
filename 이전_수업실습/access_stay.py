# import csv, json
# from datetime import datetime
# ACCESS = "data/access_log.csv"
# CONFIG = "data/config.json"
# DAY = "2026-12-03"

# def to_time(hhmm):
#     return datetime.strptime"2026-12-03" + hhmm, "%Y-%m-%d %H:%M")

# def calc_stays(rows):
#     inside = {}
#     stays = []
#     for r in rows:
#         key = (r["사번"], r["구역"])
#         if r["방향"] == "IN":
#             inside[key] = to_time(r["시각"])
#         elif r["방향"] == "OUT" and key in inside:
#             enter = inside.pop(key)
#             leave = to_time(r["시각"])
#             minutes = int((leave - enter).total_seconds() // 60)
#             stays.append({
#                 "사번": r["사번"],
#                 "구역": r["구역"],
#                 "입장": enter.strftime("%H:%M"),
#                 "퇴장": leave.strftime("%H:%M"),
#                 "분": minutes,
#             })
#     still = [{"사번": wid, "구역": zone, "입장": t.strftime("%H:%M")}
#              for (wid, zone), t in inside.items()]
#     return stays, still

# with open(ACCESS, "r", encoding="utf-8") as f:
#     rows = list(csv.DictReader(f))
# with open(CONFIG, "r", encoding="utf-8") as f:
#     config = json.load(f)

# stays, still = calc_stays(rows)
# over = 0
# for s in stays:
#     limit = config["zones"][s["구역"]]["max_stay_min"]
#     if s["분"] > limit:
#         over += 1
#         print(f"  {s['사번']} {s['구역']} {s['입장']}~{s['퇴장']} {s['분']}분  ← 초과 (기준 {limit}분)")
# print(f"체류 초과: {over} 건")
# print("퇴장 기록 없음:", still)
