import numpy as np  # 꼭짓점에 배율을 곱하고 정수 좌표로 바꾸려고 불러온다
import cv2  # 화면 크기, 구역 마스크, 조끼 색, 경계선을 다루려고 불러온다

BASE = (320, 240)  # 꼭짓점을 정해 둔 기준 화면의 가로, 세보다
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]  # 기준 화면의 위험구역 꼭짓점이다
photos = {"day320": cv2.imread("data/cctv_day.png"),
          "day640": cv2.resize(cv2.imread("data/cctv_day.png"), (640, 480)),
          "night480": cv2.resize(cv2.imread("data/cctv_night.png"), (480, 360))}  # 크기와 밝기가 다른 사진 세 장이다


def scale_points(points, base_size, img):
    view_h, view_w = img.shape[:2]  # 지금 사진의 세로, 가로를 꺼낸다
    base_w, base_h = base_size  # 꼭짓점을 저장한 기준 화면의 가로, 세보다
    ratio = np.array([view_w / base_w, view_h / base_h])  # 가로 배율과 세로 배율을 따로 구한다
    scaled = np.array(points) * ratio  # 각 꼭짓점에 배율을 곱해 지금 화면 좌표로 늘린다
    return np.array([[round(x), round(y)] for x, y in scaled]).astype(np.int32)  # 반올림한 뒤 그리기용 정수로 바꾼다


def zone_ratio(img, poly, v_low):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 조끼 주황은 색상과 명도로 나눠야 고를 수 있다
    vest = cv2.inRange(hsv, np.array([5, 150, v_low]), np.array([20, 255, 255]))  # 채도 하한은 150으로 고정하고 명도 하한만 바꾼다
    zone = np.zeros(img.shape[:2], np.uint8)  # 구역 안만 남기려고 검은 마스크를 만든다
    cv2.fillPoly(zone, [poly], 255)  # 맞춘 다각형 안을 흰색으로 채운다
    inside = cv2.bitwise_and(zone, vest)  # 구역 안이면서 조끼 색인 칸만 남긴다
    return inside.sum() / zone.sum() * 100  # 픽셀 수 대신 구역 넓이로 나눈 비율이다


for name, img in photos.items():  # 세 사진을 같은 구역 기준으로 비교한다
    height, width = img.shape[:2]  # 출력에 쓸 지금 사진의 세로, 가로다
    poly = scale_points(points, BASE, img)  # 기준 꼭짓점을 이 사진 크기에 맞춘다
    ratio120 = zone_ratio(img, poly, 120)  # 낮에 맞춘 명도 하한 120으로 구역 안 비율을 구한다
    ratio40 = zone_ratio(img, poly, 40)  # 밤에 맞추려고 낮춘 명도 하한 40으로 다시 구한다
    if abs(ratio120 - ratio40) > 1:  # 1%p보다 벌어지면 밝기 때문에 결과가 달라진 것이다
        mark = "밝기 영향"
    else:  # 차이가 작으면 같은 낮 사진처럼 하한을 바꿔도 비율이 유지된다
        mark = "차이 없음"
    print(f"{name} {width}×{height} V120 {ratio120:.1f}% / V40 {ratio40:.1f}% {mark}")  # 두 하한의 비율을 나란히 출력한다
    view = img.copy()  # 경계선은 비율 계산이 끝난 복사본에만 그린다
    cv2.polylines(view, [poly], True, (0, 0, 255), 2)  # 맞춘 구역 테두리를 두께 2로 닫는다
    cv2.imwrite(f"zone_{name}.png", view)  # 사진마다 경계선이 들어간 그림을 저장한다

print("정리: 크기가 다르면 픽셀 수도 달라지므로 구역 넓이로 나눈 비율로 비교한다.")  # 픽셀 수 대신 비율로 비교하는 이유를 한 줄로 적는다
