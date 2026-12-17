import numpy as np  # V 하한만 바꾼 색 범위를 inRange에 넘기려고 불러온다
import cv2  # 낮·밤 사진을 HSV로 바꾸고 잡힌 칸 수를 세려고 불러온다

photos = {"day": cv2.imread("data/cctv_day.png"), "night": cv2.imread("data/cctv_night.png")}  # 같은 조끼를 밝은 사진과 어두운 사진에서 비교한다
vests = [(60, 120, 80, 170), (190, 160, 206, 195)]  # 조끼 두 벌의 왼쪽, 위, 오른쪽, 아래다
v_list = [120, 80, 40, 20]  # 시험할 명도 하한이다
TOTAL = 1560  # 조끼 두 벌의 칸 수라 비율을 나눌 분모다

upper = np.array([20, 255, 255])  # 색상은 주황 20까지로 막아 노란 선은 빼 둔다
hsv_photos = {}  # 사진 이름과 HSV를 묶어 마스크를 만들 때 다시 변환하지 않는다
for name, img in photos.items():  # day 다음에 night 순서로 대표 색을 읽는다
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 밝기만 다른지 보려면 색과 명도가 나뉜 HSV가 필요하다
    hsv_photos[name] = hsv  # 같은 배열로 네 가지 V 하한을 시험한다
    print(f"{name} 조끼 HSV {hsv[140, 70]}")  # 지정 칸은 x=70, y=140이라 세로는 먼저 읽는다

passed = []  # 낮과 밤 모두 95% 이상인 V 하한만 모은다
for v_low in v_list:  # 하한 120, 80, 40, 20을 하나씩 적용한다
    rates = {}  # 이 하한에서 day와 night가 조끼를 몇 비율로 찾았는지 적는다
    for name, hsv in hsv_photos.items():  # 같은 하한을 두 사진에 같이 쓴다
        lower = np.array([5, 150, v_low])  # 채도 150 미만은 밤의 흐린 주황이라 조끼 밖 칸이 늘어난다
        mask = cv2.inRange(hsv, lower, upper)  # 범위 안은 255, 밖은 0인 마스크가 된다
        found = 0  # 조끼 박스 안에서 잡힌 칸만 따로 센다
        for x1, y1, x2, y2 in vests:  # 작업자 두 명의 조끼를 순서대로 자른다
            found += cv2.countNonZero(mask[y1:y2, x1:x2])  # 사진은 위:아래, 왼쪽:오른쪽 순서다
        outside = cv2.countNonZero(mask) - found  # 전체 검출에서 조끼 칸을 빼면 조끼 밖이다
        rates[name] = found / TOTAL  # 95% 조건은 칸 수가 아니라 비율로 비교한다
        print(f"V {v_low:3} {name:<6}조끼 {found:4} / {TOTAL} 조끼 밖 {outside}")  # 자릿수를 맞춰 출력 예와 같은 줄로 적는다
    if rates["day"] >= 0.95 and rates["night"] >= 0.95:  # 두 사진이 모두 기준을 넘겨야 같이 쓸 수 있다
        passed.append(v_low)  # 통과한 하한만 후보에 남긴다

chosen = max(passed)  # 통과한 값 중 가장 큰 하한이 어두운 픽셀을 가장 많이 거른다
print(f"통과한 V 하한: {passed}")  # 같이 쓸 수 있는 후보를 먼저 보여 준다
print(f"선택: {chosen} - 낮과 밤의 조끼를 찾으면서 어두운 픽셀은 가장 많이 거른다")  # 가장 큰 값을 고른 이유를 한 줄로 적는다
