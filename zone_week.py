# import numpy as np

# # 행 순서가 구역 이름이라, 이름으로 행 번호를 찾으려고 리스트로 둔다
# zones = ["A구역", "B구역", "C구역", "D구역"]
# # 열 순서가 월~일이라, 요일 이름으로 열 번호를 찾는다
# days = ["월", "화", "수", "목", "금", "토", "일"]
# # 한 칸은 그 구역·그 요일의 위반 건수다. 행 4, 열 7
# week = np.array([[3, 1, 4, 2, 0, 1, 0],
#                  [2, 2, 1, 5, 3, 0, 0],
#                  [0, 1, 0, 1, 2, 4, 3],
#                  [1, 0, 2, 1, 1, 0, 1]])

# # ① 행 4·열 7인지 표 크기로 확인하고, 칸 전체를 더해 주간 합계를 낸다
# print("표 크기:", week.shape, "주간 합계:", int(week.sum()))

# # ② B구역이 몇 번째 행인지 이름으로 찾는다
# b_row = zones.index("B구역")
# # 행만 자르면 B구역 월~일 일곱 칸이 나온다
# b_week = week[b_row]
# # 일곱 칸과 그 합을 한 줄로 보여 준다
# print("B구역 주간:", b_week, "합", int(b_week.sum()))

# # ③ 수요일이 몇 번째 열인지 이름으로 찾는다
# wed_col = days.index("수")
# # 모든 행에서 수요일 열만 세로로 꺼낸다
# print("수요일 전 구역:", week[:, wed_col])

# # ④ 월~금은 앞 5열이고, 토~일은 5열부터 끝까지다
# weekday = week[:, :5]
# weekend = week[:, 5:]
# # 주중 부분 표의 크기와 합, 주말 합을 한 줄로 적는다
# print(
#     "주중 표 크기:", weekday.shape,
#     "주중 합:", int(weekday.sum()),
#     "주말 합:", int(weekend.sum()),
# )

# # ⑤ 구역별 합을 담을 리스트. 나중에 배열로 바꿔 최댓값 위치를 찾는다
# zone_sums = []
# # 행 수만큼 돌아야 네 구역을 빠짐없이 더한다
# for i in range(week.shape[0]):
#     # 한 구역 행의 합을 리스트 끝에 붙인다
#     zone_sums.append(int(week[i].sum()))
# # argmax를 쓰려고 리스트를 배열로 바꾼다
# zone_sums = np.array(zone_sums)
# # 합이 가장 큰 행 번호가 최다 구역이다
# top_row = int(np.argmax(zone_sums))
# # 배열을 그대로 찍으면 한 자리 6 앞에 공백이 한 칸 더 붙고, 옆에 최다 구역을 잇는다
# print("구역별 합계:", zone_sums, "→ 최다", zones[top_row])

# # ⑥ C구역이 몇 번째 행인지 이름으로 찾는다
# c_row = zones.index("C구역")
# # C구역 토·일 두 칸만 더하면 주말 건수다
# c_weekend = int(week[c_row, 5:].sum())
# # C구역 월~금 다섯 칸만 더하면 주중 건수다
# c_weekday = int(week[c_row, :5].sum())
# # 건수와 '건' 사이를 붙이고, 주말을 앞에 적어 예시 문장과 맞춘다
# print(f"C구역 주말 {c_weekend}건 / 주중 {c_weekday}건")

# # ⑦ 관리자 보고 제목을 먼저 찍는다
# print("[관리자 보고]")
# # 최다 구역 이름과 건수를 네 칸 들여 보고 문장으로 적는다
# print(
#     f"    이번 주 위반이 가장 많은 구역은 "
#     f"{zones[top_row]}({int(zone_sums[top_row])}건)입니다."
# )
# # C구역 주말 문제를 같은 들여쓰기로 다음 줄에 적는다
# print(f"    C구역은 주말에 {c_weekend}건이 몰려 주말 특근 관리가 필요합니다.")
