# # 문제 데이터
# REQUIRED = {"helmet", "vest", "shoes"}

# workers = {
#     "W001": {"name": "김안전", "team": "A팀", "ppe": {"helmet", "vest", "shoes"}},
#     "W002": {"name": "이작업", "team": "B팀", "ppe": {"helmet"}},
#     "W003": {"name": "박관리", "team": "A팀", "ppe": {"helmet", "vest"}},
#     "W004": {"name": "정안전", "team": "B팀", "ppe": set()},
# }

# # 1. 빠진 사람 수
# missing_count = {}
# #미착용인원
# team_bad = {}
# #2개 이상 빠진 사람
# danger = []

# for wid, info in workers.items():
#     missing = REQUIRED - info["ppe"]
#     if missing:
#         print(f"X {info['name']}: {list(missing)} 미착용")
#         team_bad[info["team"]] = team_bad.get(info["team"], 0) + 1
#         for item in missing:
#             missing_count[item] = missing_count.get(item, 0) + 1
#             if len(missing) >= 2:
#                 danger.append(info["name"])
#         else:
#             print(f"✓ {info['name']}: 완전 착용")
# print(f"팀별 미착용:", team_bad)
# print(f"종류별 부족:", missing_count)
# print(f"위험 작업자: {danger}")



