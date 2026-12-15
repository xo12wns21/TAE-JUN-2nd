# import numpy as np  # 사람 행과 항목 열을 잘라 합·평균·최솟값을 구하려고 넘파이를 쓴다

# # 주어진 데이터
# names = ["김민준", "이서연", "박민수", "최지우", "정하늘"]
# items = ["보호구", "작업절차", "위험인지", "비상대응"]
# scores = np.array([[90, 85, 78, 88],
#                    [72, 95, 80, 66],
#                    [55, 70, 82, 75],
#                    [88, 58, 91, 84],
#                    [95, 92, 89, 97]])

# # ① 행 5, 열 4인지 표 크기로 먼저 확인한다
# print("표 크기:", scores.shape)
# # 박민수가 몇 번째 행인지 이름으로 찾는다
# park_row = names.index("박민수")
# # 그 행 전체가 박민수의 4항목 점수다
# park_scores = scores[park_row]
# # 네 칸의 평균을 구한다
# park_mean = park_scores.mean()
# # 예시처럼 이름, 4항목, 평균을 한 줄로 보여 준다
# print("박민수:", park_scores, "평균", park_mean)

# # ② 보호구가 몇 번째 열인지 항목 이름으로 찾는다
# gear_col = items.index("보호구")
# # 모든 행에서 보호구 열만 세로로 꺼낸다
# gear_scores = scores[:, gear_col]
# # 가장 낮은 점수가 있는 행 번호가 그 사람이다
# low_gear_row = int(gear_scores.argmin())
# # 보호구 점수와 최저 득점자 이름을 화살표로 잇는다
# print("보호구 점수:", gear_scores, "→ 최저", names[low_gear_row])

# # ③ 사람별 평균을 담을 리스트. 나중에 배열로 바꿔 최댓값 위치를 찾는다
# person_means = []
# # 행 수만큼 돌아야 다섯 명을 빠짐없이 본다
# for i in range(scores.shape[0]):
#     # 한 사람 행의 평균을 리스트 끝에 붙인다
#     person_means.append(scores[i].mean())
# # argmax·argmin을 쓰려고 리스트를 배열로 바꾼다
# person_means = np.array(person_means)
# # 다섯 명의 평균을 순서대로 보여 준다
# print("사람별 평균:", person_means)
# # 평균이 가장 큰 행 번호가 최고 득점자다
# best_row = int(person_means.argmax())
# # 평균이 가장 작은 행 번호가 최저 득점자다
# worst_row = int(person_means.argmin())
# # 최고와 최저 이름만 슬래시로 한 줄에 적는다
# print("최고:", names[best_row], "/", "최저:", names[worst_row])

# # ④ 한 항목이라도 60점 미만인 이름을 모은다
# retrain = []
# # 사람마다 가장 낮은 항목을 봐야 미달이 있는지 안다
# for i in range(scores.shape[0]):
#     # 그 사람 최솟값이 60 미만이면 재교육 대상이다
#     if scores[i].min() < 60:
#         # 행 번호를 이름으로 바꿔 명단에 넣는다
#         retrain.append(names[i])
# # 재교육 명단을 보여 준다
# print("재교육 대상:", retrain)

# # ⑤ 관리자 보고 제목을 먼저 찍는다
# print("[관리자 보고]")
# # 60점 미만 인원과 이름을 다음 주 배정 문장으로 적는다
# print(
#     f"    60점 미만 항목이 있는 {len(retrain)}명"
#     f"({', '.join(retrain)})을 다음 주 재교육에 배정합니다."
# )
