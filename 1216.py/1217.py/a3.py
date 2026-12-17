import numpy as np  # 다각형 꼭짓점과 빈 마스크를 만들려고 불러온다
import cv2  # 구역을 칠하고 조끼 색과 겹치는 칸을 세려고 불러온다

img = cv2.imread("data/cctv_day.png")  # 구역과 조끼 색을 같이 볼 주간 사진이다
zones = {"위험구역": [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]],
         "통로": [[0, 103], [170, 103], [170, 205], [0, 205]]}  # 위험구역은 오른쪽 위 모서리가 잘린 다각형이다


def zone_mask(img, points):
    mask = np.zeros(img.shape[:2], np.uint8)  # 사진과 같은 크기의 검은 화면이라 다각형 밖은 0이다
    poly = np.array(points, dtype=np.int32)  # fillPoly는 꼭짓점을 32비트 정수로 받는다
    cv2.fillPoly(mask, [poly], 255)  # 꼭짓점을 이은 안쪽만 흰색으로 채운다
    return mask  # 구역 안은 255, 밖은 0인 마스크를 돌려준다


hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 주황 조끼는 색상과 채도로 나눠야 고를 수 있다
vest = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))  # 주간 사진에서 조끼만 남기던 범위다
kept = np.zeros(img.shape[:2], np.uint8)  # 두 구역을 합쳐 그림으로 남길 마스크다
inside = 0  # 구역 안에 들어간 조끼 픽셀을 모아 구역 밖을 계산한다

for name, points in zones.items():  # 위험구역 다음에 통로를 같은 방식으로 센다
    zone = zone_mask(img, points)  # 꼭짓점으로 그 구역만 흰색인 마스크를 만든다
    area = cv2.countNonZero(zone)  # 흰색 칸 수가 다각형의 넓이다
    hit = cv2.bitwise_and(zone, vest)  # 구역 안이면서 조끼 색인 칸만 남긴다
    count = cv2.countNonZero(hit)  # 그 칸 수가 구역 안 조끼 픽셀이다
    inside += count  # 나중에 전체 조끼에서 빼려고 더한다
    kept = cv2.bitwise_or(kept, zone)  # 겹치지 않는 두 구역을 한 마스크에 모은다
    print(f"{name} 넓이 {area} 조끼 색 {count} ({count / area * 100:.1f}%)")  # 넓이와 조끼 수, 비율을 출력 예 형식으로 적는다

outside = cv2.countNonZero(vest) - inside  # 어느 구역에도 안 들어간 조끼 색이다
print(f"구역 밖 조끼 색: {outside}")  # 확인 값 0과 맞는지 출력한다
only = cv2.bitwise_and(img, img, mask=kept)  # 두 구역 밖 픽셀은 검게 지운다
cv2.imwrite("zones_only.png", only)  # 구역 두 곳만 남은 그림을 저장한다
