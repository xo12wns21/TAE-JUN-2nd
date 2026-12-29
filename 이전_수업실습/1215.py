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



# 탐지 8건을 신뢰도와 종류로 걸러 표시용 라벨을 만든다
# import numpy as np

# # 칸마다 탐지된 물체 이름이다
# labels = np.array(["사람", "사람", "지게차", "사람", "박스", "사람", "지게차", "사람"])
# # 같은 순서의 신뢰도다. 0.5 이상만 믿기로 한다
# scores = np.array([0.91, 0.42, 0.88, 0.67, 0.35, 0.55, 0.49, 0.97])
# # 0부터 7까지 번호를 만들어 둔다. 조건에 걸린 칸의 번호를 꺼낼 때 쓴다
# order = np.arange(8)
# # 0.5 이상인 칸만 True다. 이 마스크로 믿을 탐지를 고른다
# trusted = scores >= 0.5
# # True 개수가 믿을 탐지 수이고, 평균에 100을 곱하면 비율이 된다
# print(f"믿을 탐지: {trusted.sum()} 건 ({int(trusted.mean() * 100)}%)")
# # 마스크로 걸러 믿을 탐지의 종류와 신뢰도만 보여 준다
# print(labels[trusted], scores[trusted])
# # 믿을 만하면서 종류가 사람인 칸만 작업자로 센다
# workers = (scores >= 0.5) & (labels == "사람")
# # True를 더하면 작업자 수가 된다
# print(f"작업자: {workers.sum()} 명")
# # 0.4 이상이고 0.6 미만인 칸은 애매해서 다시 봐야 한다
# recheck = (scores >= 0.4) & (scores < 0.6)
# # 그 조건이 True인 번호만 꺼낸다
# print(f"재확인 대상 번호: {order[recheck]}")
# # 사람이 아니거나 신뢰도가 0.5 미만이면 제외한다
# dropped = (~(labels == "사람")) | (scores < 0.5)
# # 제외 조건에 걸린 번호를 보여 준다
# print(f"제외 번호: {order[dropped]}")
# # 0.5 미만은 무시로 바꾸고, 나머지는 원래 종류를 남긴다
# shown = np.where(scores < 0.5, "무시", labels)
# # 화면에 붙일 라벨을 보여 준다
# print(shown)

# import numpy as np
# import matplotlib.pyplot as plt

# img = np.zeros((4, 6, 3), dtype=np.uint8) #검은 컬러 캔버스
# img[:, 0:2] = [255, 0, 0] # 왼쪽 빨간색
# img[:, 2:4] = [0, 255, 0] # 가운데 초록색
# img[:, 4:6] = [225, 200, 0] # 오른쪽 노란색

# print(img.shape) #(4, 6, 3)
# print(img[0, 5]) #[225 200 0]
# red = img[:, :, 0]
# print(red.shape, red[0]) #[255 0 0]

# plt.imshow(img) # 이미지 표시
# plt.show() # 창 닫기

# # CCTV 사진을 배열로 읽어 흑백, 반전, 밝은 칸만 한 장으로 저장한다
# import numpy as np
# from PIL import Image
# import matplotlib.pyplot as plt

# # 실습 사진 위치다. 세로 240, 가로 320 컬러 파일이다
# PATH = "data/cctv_day.png"
# # 파일을 열어 픽셀 배열로 바꾼다. 값은 0~255 정수다
# img = np.array(Image.open(PATH))
# # 배열 크기와 자료형을 보여 준다
# print(img.shape, img.dtype)
# # shape는 세로, 가로 순서라 가로와 세로를 바꿔 적는다
# print(f"가로 {img.shape[1]} × 세로 {img.shape[0]}")
# # 배열은 [세로, 가로]라 안전모 좌표 x=70, y=112는 이 칸이다
# helmet = img[112, 70]
# # 같은 세로줄에서 더 아래인 y=140이 조끼 칸이다
# vest = img[140, 70]
# # 두 칸의 R, G, B를 한 줄에 보여 준다
# print(f"안전모: {helmet} / 조끼: {vest}")
# # 채널 0이 빨강이다. 모든 칸의 빨강만 꺼낸다
# red = img[:, :, 0]
# # 채널이 빠져 세로와 가로만 남았는지 본다
# print(f"빨강 채널: {red.shape}")
# # 사람 눈이 느끼는 비율로 R, G, B에 가중치를 둔다
# weights = np.array([0.299, 0.587, 0.114])
# # 채널을 곱해 더한 뒤 다시 0~255 정수로 만든다
# gray = (img * weights).sum(axis=2).astype(np.uint8)
# # 255에서 빼면 밝은 곳이 어두워지는 반전이다
# inverted = 255 - gray
# # 200 이상인 칸만 밝은 픽셀로 표시한다
# bright_mask = gray >= 200
# # 밝은 칸은 값을 남기고 나머지는 검게 지운다
# bright = np.where(bright_mask, gray, 0).astype(np.uint8)
# # True 개수가 밝은 픽셀 수이고, 평균에 100을 곱하면 비율이다
# bright_count = bright_mask.sum()
# bright_ratio = np.round(bright_mask.mean() * 100, 1)
# # 개수와 소수 첫째 자리 비율을 보여 준다
# print(f"밝은 픽셀 {bright_count}개 ({bright_ratio}%)")
# # 흑백, 반전, 밝은 칸 화면을 가로로 붙인다
# compare = np.hstack([gray, inverted, bright])
# # 이어 붙인 화면의 크기를 보여 준다
# print(f"비교 화면: {compare.shape}")
# # 0은 검정, 255는 흰색으로 한 파일에 저장한다
# plt.imsave("compare.png", compare, cmap="gray", vmin=0, vmax=255)

# # 소음 센서 24시간 기록을 보정하고, 위험·주의 시간으로 관리자 보고를 만든다
# import numpy as np

# # 0~11시, 12~23시 순서로 센서가 기록한 소음이다. 2dB 낮게 재져 있다
# noise = np.array([62, 60, 58, 61, 63, 70, 78, 84, 88, 86, 83, 79,
#                   76, 82, 87, 89, 85, 80, 72, 68, 65, 63, 62, 61])
# # 0부터 23까지 시각이다. 조건에 걸린 칸의 시를 꺼낼 때 쓴다
# hours = np.arange(24)

# # ① 센서가 2dB 낮으므로 모든 칸에 2를 더해 실제 소음으로 맞춘다
# fixed = noise + 2
# # 하루 평균은 소수 첫째 자리만 남긴다
# mean_db = np.round(fixed.mean(), 1)
# # 가장 큰 소음과, 그 칸 번호가 곧 최대 시각이다
# max_db = fixed.max()
# max_hour = fixed.argmax()
# # 보정 평균, 최대값, 그 시각을 한 줄로 보여 준다
# print(f"보정 후 평균: {mean_db} dB / 최대: {max_db} dB {max_hour} 시")

# # ② 85dB 이상인 칸만 위험으로 표시한다
# danger = fixed >= 85
# # 같은 마스크로 위험 시각만 꺼낸다
# danger_hours = hours[danger]
# # 위험 시간 수와 시각 목록을 보여 준다
# print(f"85dB 이상: {danger.sum()} 시간 → {danger_hours} 시")

# # ③ 80 이상이고 85 미만인 칸만 주의다. 위험과 겹치지 않게 둘 다 본다
# caution = (fixed >= 80) & (fixed < 85)
# # 주의에 해당하는 시각만 보여 준다
# print(f"주의(80~84): {hours[caution]} 시")

# # ④ 업무시간은 8시부터 17시까지라 그 10칸만 잘라 비율을 낸다
# work = fixed[8:18]
# # 85 이상인 칸의 비율에 100을 곱하면 업무시간 위험 비율이 된다
# work_ratio = int(round((work >= 85).mean() * 100))
# # 정수 퍼센트로 보여 준다
# print(f"업무시간 85dB 이상 비율: {work_ratio}%")

# # ⑤ 85 이상은 위험, 그다음 80 이상은 주의, 나머지는 정상으로 이름을 붙인다
# status = np.where(fixed >= 85, "위험", np.where(fixed >= 80, "주의", "정상"))
# # 12시부터 17시까지만 잘라 상태를 보여 준다
# print(f"12~17시: {status[12:18]}")

# # ⑥ 관리자 보고 제목을 먼저 적는다
# print("[관리자 보고]")
# # 하루 위험 시간 수와 업무시간 비율을 한 줄로 보고한다
# print(f"  85dB 이상이 하루 {danger.sum()}시간, 업무시간의 {work_ratio}%입니다.")
# # 위험 시각의 처음과 끝이 귀마개를 점검할 구간이다
# print(f"  {danger_hours[0]}~{danger_hours[-1]}시 작업자는 귀마개 착용을 점검해야 합니다.")

# # 카메라 4대의 시간별 밝기에서 어두운 곳을 찾고, 설비동만 2배로 다시 점검한다
# import numpy as np

# # 행 번호로 카메라 이름을 꺼내기 위해 입구부터 적어 둔다
# cams = np.array(["입구", "통로", "설비동", "창고"])
# # 한 줄이 카메라 하나이고, 칸은 8시부터 19시까지 평균 밝기다
# light = np.array([[80, 82, 85, 84, 83, 81, 60, 40, 35, 33, 32, 30],
#                   [70, 72, 71, 73, 72, 70, 66, 62, 58, 57, 55, 54],
#                   [45, 44, 46, 47, 45, 44, 43, 42, 41, 40, 40, 39],
#                   [90, 92, 95, 96, 94, 93, 91, 88, 85, 83, 82, 80]])
# # 열 번호와 같은 순서의 시각이다. 어두운 칸의 시를 꺼낼 때 쓴다
# hours = np.arange(8, 20)

# # ① shape는 (행, 열)이라 카메라 4대, 시간 12칸인지 확인한다
# # 출력: 표 크기: (4, 12)
# print(f"표 크기: {light.shape}")
# # 카메라별 평균은 한 행의 12시간을 가로로 모은다. axis=1, 소수 첫째 자리
# # 출력: 카메라별 평균: [60.4 65.  43.  89.1]
# print(f"카메라별 평균: {np.round(light.mean(axis=1), 1)}")
# # 시간별 평균은 네 카메라를 세로로 모은다. axis=0. 가장 작은 열의 시각을 고른다
# # 출력: 가장 어두운 시각: 19 시
# print(f"가장 어두운 시각: {hours[light.mean(axis=0).argmin()]} 시")

# # ② 50 미만만 어두운 칸이다. 행마다 True를 더하면 카메라별 어두운 시간 수다
# # 출력: 어두운 시간 수: [ 5  0 12  0]
# dark_count = (light < 50).sum(axis=1)
# print(f"어두운 시간 수: {dark_count}")

# # ③ 12시간의 절반은 6시간이다. 그 이상인 행의 이름만 꺼낸다
# # 출력: 하루 절반 이상 어두운 카메라: ['설비동']
# print(f"하루 절반 이상 어두운 카메라: {cams[dark_count >= 6]}")

# # ④ 설비동만 2배라 세 번째 행만 2다. 세로로 세워야 행마다 다른 배수가 곱해진다
# # 정수로 곱하면 최저가 30으로만 찍혀, 예시의 30. 과 달라진다. 그래서 실수로 둔다
# rates = np.array([1, 1, 2, 1], dtype=float).reshape(4, 1)
# # 보정 밝기가 0보다 작거나 255보다 크면 그 범위로 자른다
# fixed = np.clip(light * rates, 0, 255)
# # 행마다 가장 낮은 밝기다. 설비동은 2배가 되어 최저가 78이 된다
# # 출력: 보정 후 카메라별 최저: [30. 54. 78. 80.]
# print(f"보정 후 카메라별 최저: {fixed.min(axis=1)}")

# # ⑤ 보정 뒤에도 50 미만인 칸이다. 전체 개수와, 그런 칸이 하나라도 있는 카메라를 같이 본다
# # 출력: 보정해도 어두운 칸: 5 개 → ['입구']
# still_dark = fixed < 50
# print(f"보정해도 어두운 칸: {still_dark.sum()} 개 → {cams[still_dark.any(axis=1)]}")

# # 입구 행에서 아직 어두운 칸의 첫 시각이다. 야간 조명 문장에 이 시를 넣는다
# night_hour = hours[still_dark[0]][0]
# # ⑥ 설비동은 12시간 모두 50 미만이라 2배 보정이 필요하다고 보고한다
# print("[관리자 보고]")
# # 출력:   설비동 카메라는 하루 내내 50 미만이라 2배 보정이 필요합니다.
# print("  설비동 카메라는 하루 내내 50 미만이라 2배 보정이 필요합니다.")
# 출력:   입구 카메라는 15시 이후 어두워져 야간 조명 설치를 검토해야 합니다.
# print(f"  입구 카메라는 {night_hour}시 이후 어두워져 야간 조명 설치를 검토해야 합니다.")

# # 탐지 9건 중 위험구역 안의 믿을 만한 사람만 침입으로 가린다
# import numpy as np

# # 탐지된 순서대로 종류를 적는다. 번호는 0번부터다
# labels = np.array(["사람", "사람", "지게차", "사람", "박스", "사람", "지게차", "사람", "사람"])
# # 같은 순서의 신뢰도다. 0.5 이상만 침입으로 믿는다
# scores = np.array([0.95, 0.88, 0.91, 0.45, 0.60, 0.72, 0.83, 0.38, 0.93])
# # 사진에서 읽은 중심의 가로 위치다
# x = np.array([70, 198, 250, 220, 140, 290, 40, 300, 120])
# # 사진에서 읽은 중심의 세로 위치다
# y = np.array([150, 180, 170, 200, 90, 140, 215, 210, 160])
# # 0부터 8까지 번호다. 조건에 걸린 탐지의 번호를 꺼낼 때 쓴다
# idx = np.arange(len(labels))

# # ① 위험구역은 가로 180~309, 세로 130~224다. 끝은 포함하지 않으려고 < 를 쓴다
# inside = (x >= 180) & (x < 310) & (y >= 130) & (y < 225)
# # True 개수가 구역 안 탐지 수이고, 같은 마스크로 번호만 꺼낸다
# # 출력: 구역 안 탐지: 5 건 → [1 2 3 5 7]
# print(f"구역 안 탐지: {inside.sum()} 건 → {idx[inside]}")

# # ② 구역 안이면서 사람이고 신뢰도 0.5 이상인 칸만 침입이다
# intrusion = inside & (labels == "사람") & (scores >= 0.5)
# # 침입 번호를 하나씩 꺼내 좌표와 신뢰도를 적는다
# for number in idx[intrusion]:
#     # 출력:   침입 1번 : 위치 (198, 180), 신뢰도 0.88
#     # 출력:   침입 5번 : 위치 (290, 140), 신뢰도 0.72
#     print(f"  침입 {number}번 : 위치 ({x[number]}, {y[number]}), 신뢰도 {scores[number]}")

# # ③ 구역 안 사람이지만 신뢰도가 0.5 미만이면 다시 봐야 한다
# recheck = inside & (labels == "사람") & (scores < 0.5)
# # 출력: 재확인 대상: [3 7]
# print(f"재확인 대상: {idx[recheck]}")

# # ④ 구역 밖은 inside를 뒤집는다. 그중 지게차만 센다
# outside_forklift = (~inside) & (labels == "지게차")
# # 출력: 구역 밖 지게차: 1 대
# print(f"구역 밖 지게차: {outside_forklift.sum()} 대")

# # ⑤ 침입이면 침입, 재확인이면 확인, 나머지는 - 다. where를 두 번 겹친다
# status = np.where(intrusion, "침입", np.where(recheck, "확인", "-"))
# # 출력: 상태: ['-' '침입' '-' '확인' '-' '침입' '-' '확인' '-']
# print(f"상태: {status}")

# # ⑥ 침입 인원과 재확인 건수로 관리자 보고 한 줄을 만든다
# print("[관리자 보고]")
# # 출력:   위험구역에 작업자 2명 진입, 재확인 2건. 설비 정지 여부를 확인해야 합니다.
# print(f"  위험구역에 작업자 {intrusion.sum()}명 진입, 재확인 {recheck.sum()}건. 설비 정지 여부를 확인해야 합니다.")

# CCTV를 흑백으로 바꾼 뒤 밝기 기준마다 밝은 픽셀을 세고, 기준 200 화면을 저장한다
# import numpy as np
# from PIL import Image
# import matplotlib.pyplot as plt

# # 실습 사진 위치다. 세로 240, 가로 320 컬러 파일이다
# PATH = "data/cctv_day.png"
# # y1, y2, x1, x2 다. 끝 번호는 슬라이스에서 빠지므로 225, 310까지 적는다
# ZONE = (130, 225, 180, 310)
# # 밝다 고를 기준을 낮은 값부터 올려 가며 실험한다
# THRESHOLDS = [150, 180, 200, 230, 250]

# # 파일을 열어 픽셀 배열로 바꾼다. 채널은 R, G, B다
# image = np.array(Image.open(PATH))
# # 사람 눈이 느끼는 비율로 세 채널을 섞어 흑백 밝기를 만든다
# weights = np.array([0.299, 0.587, 0.114])
# # 채널 방향으로 더한 뒤 0~255 정수로 만들어야 기준 비교가 된다
# gray = (image[:, :, :3] * weights).sum(axis=2).astype(np.uint8)
# # 위험구역만 잘라 둔다. 행 130~224, 열 180~309라 모양은 (95, 130)이다
# y1, y2, x1, x2 = ZONE
# roi = gray[y1:y2, x1:x2]
# # 출력: 화면 (240, 320), 위험구역 (95, 130)
# print(f"화면 {gray.shape}, 위험구역 {roi.shape}")

# # 한글도 칸 수를 맞춰 숫자 열과 세로줄이 맞게 한다
# # 출력:   기준 |      전체 |    구역 안 |    구역 밖
# print(f"{'기준':>4} | {'전체':>7} | {'구역 안':>7} | {'구역 밖':>7}")
# # 구역 안 밝은 픽셀이 200개 미만이 되는 첫 기준만 기억한다
# first = None
# for threshold in THRESHOLDS:
#     # 화면 전체에서 기준 이상인 칸 수다
#     total = int((gray >= threshold).sum())
#     # 위험구역 안에서만 같은 기준을 센다
#     inside = int((roi >= threshold).sum())
#     # 구역 밖은 전체에서 구역 안을 빼면 된다
#     outside = total - inside
#     # 출력 예:  200 |    3009 |     121 |    2888
#     print(f"{threshold:>4} | {total:>7} | {inside:>7} | {outside:>7}")
#     # 처음 한 번만 기록하려고 None일 때만 넣는다
#     if inside < 200 and first is None:
#         first = threshold

# # 출력: 구역 안 200개 미만이 되는 첫 기준: 200
# print(f"구역 안 200개 미만이 되는 첫 기준: {first}")
# # 기준 200 미만은 검게 지워 밝은 곳만 남긴다
# bright = np.where(gray >= 200, gray, 0).astype(np.uint8)
# # 0은 검정, 255는 흰색으로 한 파일에 저장한다
# plt.imsave("bright_200.png", bright, cmap="gray", vmin=0, vmax=255)
# # 출력: 저장: bright_200.png
# print("저장: bright_200.png")
# # 출력: [운영 메모] 구역 밖 밝은 픽셀 대부분은 창문 빛이다. ...
# print("[운영 메모] 구역 밖 밝은 픽셀 대부분은 창문 빛이다. 200은 안전모를 잡으면서 노란 테두리를 빼는 값이지만, 창문은 기준값만으로는 못 거른다.")


# # resize로 크기만 바꿔 본 앞 코드다. 이번 문제는 좌표를 같은 비율로 옮긴다
# import cv2
#
# img = cv2.imread("data/cctv_day.png")
# h, w = img.shape[:2]
# print("원본 가로", w, "세로", h)
#
# big = cv2.resize(img, (640,400))
# print("2배:", big.shape)
#
# new_w = 500
# scale = new_w / w
# new_h = round(h * scale)
# keep = cv2.resize(img, (new_w, new_h))
# print("배율:", scale, keep.shape)
#
# small = cv2.resize(img,None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
# print("절반:", small.shape)
# wrong = cv2.resize(img, (400,640))
# print("순서 실수:", wrong.shape)

# 크기를 바꾸면 좌표도 같은 비율로 옮겨야 같은 칸을 가리킨다
# import cv2

# # 낮 사진이다. 가로 320, 세로 240
# img = cv2.imread("data/cctv_day.png")
# # 세로는 행, 가로는 열이라 그 순서로 풀어 둔다
# h, w = img.shape[:2]
# # 조끼가 있는 원본 칸이다
# x, y = 70, 140

# # cv2.resize는 (가로, 세로)다. 가로는 640, 세로는 480으로 두 배가 된다
# big = cv2.resize(img, (640, 480))
# # 가로가 몇 배가 됐는지가 좌표에 곱할 배율이다
# scale = 640 / w
# # 원본 칸에 배율을 곱해야 키운 화면의 같은 자리로 간다
# bx, by = round(x * scale), round(y * scale)
# # 키운 화면에서는 바꾼 좌표로 읽어야 조끼 색이 나온다
# print("큰 화면 좌표:", (bx, by), big[by, bx])
# # 원본 좌표를 그대로 쓰면 다른 칸이라 색이 다르다
# print("좌표를 안 바꾸면:", big[y, x])

# # 키운 좌표를 배율로 나누면 원본 칸으로 돌아온다
# ox, oy = round(bx / scale), round(by / scale)
# # 돌아온 칸의 색이 원본 조끼와 같은지 본다
# print("복원:", (ox, oy), img[oy, ox])

# # 소수로 줄였다가 다시 키우면 반올림 때문에 어긋날 수 있다
# print("작은 화면은 거치면:", end=" ")
# # 181의 0.25배는 45.25라 반올림하면 45가 된다
# sx = round(181 * 0.25)

# # 45를 다시 4배하면 180이라 181로 돌아오지 않는다
# print(181, "→", sx, "→", round(sx / 0.25))
print("test")