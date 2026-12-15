# # 4구역 7일 위반을 가로·세로로 모아, 많은 곳과 밝은 줄을 찾는다
# import numpy as np

# # 행 번호로 구역 이름을 꺼내기 위해 순서대로 적어 둔다
# zones = ["A구역", "B구역", "C구역", "D구역"]
# # 열 번호로 요일 이름을 꺼내기 위해 월부터 적어 둔다
# days = ["월", "화", "수", "목", "금", "토", "일"]
# # 한 줄이 한 구역이고, 칸 하나는 그 요일의 위반 건수다
# week = np.array([[3, 1, 4, 2, 0, 1, 0],
#                  [2, 2, 1, 5, 3, 0, 0],
#                  [0, 1, 0, 1, 2, 4, 3],
#                  [1, 1, 2, 1, 1, 1, 1]])
# # 화면 난수를 매번 같게 만들려고 씨앗을 3으로 고정한다
# np.random.seed(3)
# # 6줄 8칸 화면을 40 이상 80 미만 밝기로 채운다
# screen = np.random.randint(40, 80, size=(6, 8))
# # 4번째 줄만 형광등만큼 밝혀 그 행이 눈에 띄게 한다
# screen[4, :] += 120

# # 가로로 더하면 구역이 일주일 동안 몇 건인지 나온다
# zone_sum = week.sum(axis=1)
# # 세로로 더하면 그 요일에 네 구역을 합친 건수가 나온다
# day_sum = week.sum(axis=0)
# # 구역 합계와 그 배열이 칸 몇 개인지 같이 보여 준다
# print(f"구역별: {zone_sum} {zone_sum.shape}")
# # 요일 합계와 칸 개수를 같이 보여 준다
# print(f"요일별: {day_sum} {day_sum.shape}")
# # 구역마다 가장 많이 걸린 하루만 골라 낸다
# zone_max = week.max(axis=1)
# # 요일마다 평균을 낸 뒤 소수 첫째 자리만 남긴다
# day_mean = np.round(week.mean(axis=0), 1)
# # 구역별 하루 최대 건수를 보여 준다
# print(f"구역별 최대: {zone_max}")
# # 요일별 평균을 보여 준다
# print(f"요일별 평균: {day_mean}")
# # 합이 가장 큰 열의 번호로 요일 이름을 꺼낸다
# busiest_day = days[day_sum.argmax()]
# # 합이 가장 큰 행의 번호로 구역 이름을 꺼낸다
# busiest_zone = zones[zone_sum.argmax()]
# # 위반이 가장 많은 요일과 구역을 한 줄에 적는다
# print(f"최다 요일: {busiest_day} / 최다 구역: {busiest_zone}")
# # 구역마다 요일이 얼마나 들쭉날쭉한지 소수 첫째 자리로 본다
# zone_std = np.round(week.std(axis=1), 1)
# # 표준편차가 가장 큰 구역 이름을 목록에서 꺼낸다
# uneven_zone = zones[zone_std.argmax()]
# # 흩어진 정도와 가장 들쭉날쭉한 구역을 보여 준다
# print(f"구역별 표준편차: {zone_std} → 들쭉날쭉: {uneven_zone}")
# # 줄마다 평균 밝기를 내고, 그중 가장 밝은 줄 번호를 고른다
# bright_row = screen.mean(axis=1).argmax()
# # 칸마다 평균 밝기를 내고, 그중 가장 밝은 칸 번호를 고른다
# bright_col = screen.mean(axis=0).argmax()
# # 가장 밝은 행과 열 번호를 보여 준다
# print(f"가장 밝은 행: {bright_row} / 가장 밝은 열: {bright_col}")

# import numpy as np
# # 위쪽 구역 이름이 주석이라, 점수 번호로 이름을 꺼낼 목록을 여기서 다시 적는다
# zones = ["A구역", "B구역", "C구역", "D구역"]
# # 요일 가중치와 구역 위험도를 위반표 전체에 곱해 위험 점수를 만든다
# # 이번 표의 마지막 줄은 위 문제와 달라서 표를 다시 적는다
# week = np.array([[3, 1, 4, 2, 0, 1, 0],
#                  [2, 2, 1, 5, 3, 0, 0],
#                  [0, 1, 0, 1, 2, 4, 3],
#                  [1, 0, 2, 1, 1, 0, 1]])
# # 토·일만 2배인 요일 가중치다. 열 개수와 같은 7칸이라 가로로 한 번에 곱힌다
# day_w = np.array([1, 1, 1, 1, 1, 2, 2])
# # 구역마다 다른 위험 배수다. 아직은 가로 한 줄이라 행에 바로 안 붙는다
# zone_risk = np.array([3, 2, 1, 1])
# # 열이 7칸인 가중치를 각 요일에 한 번에 곱한다
# weighted = week * day_w
# # 주말만 두 배가 된 표와 그 모양을 보여 준다
# print(weighted, weighted.shape)
# # 가로 한 줄을 세로 4칸으로 세워야 행마다 다른 배수가 된다
# risk_col = zone_risk.reshape(4, 1)
# # 세운 위험도의 모양을 보여 준다
# print(f"구역 위험도 shape: {risk_col.shape}")
# # 요일 배수와 구역 배수를 표 전체에 곱해 칸마다 위험 점수를 만든다
# score = week * day_w * risk_col
# # 칸마다의 위험 점수를 보여 준다
# print(score)
# # 한 구역의 7일을 더하면 그 구역의 위험 점수가 된다
# zone_score = score.sum(axis=1)
# # 점수가 가장 큰 행 번호로 구역 이름을 꺼낸다
# top_zone = zones[zone_score.argmax()]
# # 구역별 점수와 가장 높은 구역을 보여 준다
# print(f"위험 점수: {zone_score} → 최고 {top_zone}")
# # 세로로 안 세운 (4,)를 그대로 곱하면 열 7칸과 끝이 안 맞는다
# try:
#     # 맞는 모양이 아니라서 여기서 곱셈이 거절된다
#     week * zone_risk
# except ValueError as error:
#     # 거절된 이유와 두 모양을 그대로 보여 준다
#     print(f"ValueError: {error}")