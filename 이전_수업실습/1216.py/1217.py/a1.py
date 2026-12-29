import numpy as np  # 조끼 색의 하한과 상한을 배열로 넘기려고 불러온다
import cv2  # HSV 변환, 마스크, 색만 남기기, 저장에 쓴다

img = cv2.imread("data/cctv_day.png")  # 조끼 색을 찾을 주간 원본이다
vest_box = (60, 120, 80, 170)  # 작업자 1 조끼의 왼쪽, 위, 오른쪽, 아래
floor_box = (20, 215, 150, 235)  # 조끼로 잡히면 안 되는 바닥

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 색 종류와 밝기를 나눠야 주황만 고르기 쉽다
h, s, v = hsv[140, 70]  # 지정된 조끼 칸은 x=70, y=140이라 세로는 먼저 읽는다
print(f"조끼 H {h} S {s} V {v}")  # 그 칸의 색상, 채도, 명도를 출력한다

lower = np.array([5, 120, 120])  # 문제에서 준 주황 하한이다
upper = np.array([20, 255, 255])  # 문제에서 준 주황 상한이다
mask = cv2.inRange(hsv, lower, upper)  # 범위 안은 255, 밖은 0인 마스크가 된다

total = cv2.countNonZero(mask)  # 화면에서 조끼 색으로 잡힌 픽셀 수다
ratio = total / mask.size * 100  # 전체 화면에서 그 픽셀이 차지하는 비율이다
print(f"전체 {total}픽셀 ({ratio:.2f}%)")  # 개수와 퍼센트를 한 줄로 적는다

vx1, vy1, vx2, vy2 = vest_box  # 조끼 박스의 왼쪽, 위, 오른쪽, 아래다
vest_mask = mask[vy1:vy2, vx1:vx2]  # 사진은 세로, 가로 순서라 위:아래, 왼쪽:오른쪽으로 자른다
vest_ratio = cv2.countNonZero(vest_mask) / vest_mask.size * 100  # 조끼 박스 안에서 마스크가 채운 비율이다
print(f"조끼 영역 {round(vest_ratio)}%")  # 100이면 조끼 영역을 놓치지 않은 것이다

fx1, fy1, fx2, fy2 = floor_box  # 바닥 박스도 같은 순서로 자른다
floor_mask = mask[fy1:fy2, fx1:fx2]  # 회색 바닥이 마스크에 남으면 오탐이다
floor_ratio = cv2.countNonZero(floor_mask) / floor_mask.size * 100  # 바닥에서 조끼 색으로 잡힌 비율이다
print(f"바닥 영역 {round(floor_ratio)}%")  # 0이면 바닥을 조끼로 잘못 잡지 않은 것이다

only = cv2.bitwise_and(img, img, mask=mask)  # 마스크가 켜진 칸만 원본 색을 남긴다
cv2.imwrite("vest_only.png", only)  # 조끼 색만 남은 그림을 파일로 저장한다
