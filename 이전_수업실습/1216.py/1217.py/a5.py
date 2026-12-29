import json  # 구역 설정을 읽고 꼭짓점을 추가해 다시 저장하려고 불러온다
import numpy as np  # 꼭짓점에 배율을 곱하고 정수 좌표로 바꾸려고 불러온다
import cv2  # 화면 크기를 바꾸고 구역 면적과 경계선을 그리려고 불러온다

img = cv2.imread("data/cctv_day.png")  # 기준 해상도 320×240인 주간 사진이다
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]  # 위험구역 다각형의 기준 꼭짓점이다
sizes = [(320, 240), (640, 480), (480, 360)]  # 같은 구역을 확인할 세 화면의 가로, 세보다

with open("data/zone_config.json", encoding="utf-8") as file:  # 13일차 설정 파일을 한글이 깨지지 않게 연다
    config = json.load(file)  # 카메라, 기준 크기, 사각형 구역을 딕셔너리로 읽는다
config["polygons"] = {"위험구역": points}  # 기존 키는 두고 다각형 꼭짓점만 새로 넣는다
with open("data/zone_polygon.json", "w", encoding="utf-8") as file:  # 원본 설정은 남기고 새 파일에 저장한다
    json.dump(config, file, ensure_ascii=False)  # 한글 구역 이름이 그대로 들어가게 적는다


def scale_points(points, base_size, img):
    view_h, view_w = img.shape[:2]  # 지금 화면의 세로, 가로를 꺼낸다
    base_w, base_h = base_size  # 꼭짓점을 저장해 둔 기준 화면의 가로, 세보다
    ratio = np.array([view_w / base_w, view_h / base_h])  # 가로 배율과 세로 배율을 따로 구한다
    scaled = np.array(points) * ratio  # 각 꼭짓점에 그 배율을 곱해 지금 화면 좌표로 늘린다
    return np.array([[round(x), round(y)] for x, y in scaled]).astype(np.int32)  # 반올림한 뒤 그리기용 정수로 바꾼다


for width, height in sizes:  # 세 화면 크기를 같은 방식으로 확인한다
    view = cv2.resize(img, (width, height))  # 주간 사진을 그 가로, 세로로 키운다
    scaled = scale_points(config["polygons"]["위험구역"], config["base_size"], view)  # 저장한 꼭짓점을 이 화면에 맞춘다
    mask = np.zeros(view.shape[:2], np.uint8)  # 구역 칸만 세려고 검은 마스크를 만든다
    cv2.fillPoly(mask, [scaled], 255)  # 맞춘 다각형 안을 흰색으로 채운다
    ratio = mask.mean() / 255 * 100  # 흰색 비율이 구역이 화면에서 차지하는 비율이다
    print(f"{width}×{height} 첫 점 {scaled[0].tolist()} 마지막 점 {scaled[-1].tolist()}")  # 시작 꼭짓점과 끝 꼭짓점을 출력한다
    print(f"  구역 비율 {ratio:.1f}%")  # 크기가 달라도 약 16%인지 비교한다
    if width == 640:  # 문제에서 경계선을 남기라고 한 화면만 저장한다
        cv2.polylines(view, [scaled], True, (0, 0, 255), 2)  # 맞춘 꼭짓점을 두께 2의 빨강 선으로 닫는다
        cv2.imwrite("zone_640.png", view)  # 640 화면의 경계선 그림을 저장한다
