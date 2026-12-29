import os  # 14일차 폴더를 만들고 저장 목록을 확인하려고 불러온다
import csv  # 사진별 조끼 색 픽셀과 비율을 표로 남기려고 불러온다
import json  # 꼭짓점을 설정 파일에 넣고 다시 읽으려고 불러온다
import numpy as np  # 조끼 색 범위와 구역 마스크를 만들려고 불러온다
import cv2  # 구역을 칠하고 조끼 색만 남기려고 불러온다

# 주어진 데이터
FOLDER = os.path.join("safety_note", "day14")  # 설정, 그림, 표를 모아 둘 14일차 폴더다
USE_MOUSE = False  # True면 마우스로 꼭짓점을 찍고, False면 아래 좌표를 쓴다
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]  # 위험구역 다각형의 꼭짓점이다
photos = {"day": "data/cctv_day.png", "orange": "data/cctv_orange.png"}  # 작업자만 있는 사진과 설비 덮개가 있는 사진이다
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])  # 조끼 주황의 하한과 상한이다


def save_config(points):
    os.makedirs(FOLDER, exist_ok=True)  # 결과 파일을 넣을 폴더가 없으면 만든다
    path = os.path.join(FOLDER, "zone_config.json")  # 14일차 설정 파일 경로다
    if len(points) < 3:  # 꼭짓점이 3개보다 적으면 다각형이 아니므로 저장하지 않는다
        with open(path, encoding="utf-8") as file:  # 이미 있는 설정만 다시 읽는다
            return json.load(file)
    source = os.path.join("safety_note", "day13", "zone_config.json")  # 13일차 좌표를 지우지 않으려고 기존 파일을 연다
    with open(source, encoding="utf-8") as file:  # 한글 구역 이름이 깨지지 않게 읽는다
        config = json.load(file)  # 카메라, 기준 크기, 13일차 구역을 그대로 가져온다
    config["polygons"] = {"위험구역": points}  # 기존 항목은 두고 다각형 꼭짓점만 추가한다
    with open(path, "w", encoding="utf-8") as file:  # 14일차 파일로 새로 저장한다
        json.dump(config, file, ensure_ascii=False)  # 한글 키가 보이도록 적는다
    return config  # 방금 저장한 설정을 그대로 돌려준다


def read_zone():
    path = os.path.join(FOLDER, "zone_config.json")  # 저장한 파일을 다시 연다
    with open(path, encoding="utf-8") as file:  # 계산에는 파일에서 읽은 좌표를 쓴다
        config = json.load(file)  # polygons 항목을 딕셔너리로 되돌린다
    return np.array(config["polygons"]["위험구역"], dtype=np.int32)  # 칠하기용 정수 꼭짓점으로 바꾼다


def count_vest(img, poly):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 조끼 주황은 색상과 채도로 나눠야 고를 수 있다
    vest = cv2.inRange(hsv, LOWER, UPPER)  # 범위 안은 255, 밖은 0인 조끼 색 마스크다
    zone = np.zeros(img.shape[:2], np.uint8)  # 구역 안만 세기 위해 검은 마스크를 만든다
    cv2.fillPoly(zone, [poly], 255)  # 파일에서 읽은 다각형 안을 흰색으로 채운다
    inside = cv2.bitwise_and(zone, vest)  # 구역 안이면서 조끼 색인 칸만 남긴다
    count = int(inside.sum() // 255)  # 흰 칸 수가 조끼 색 픽셀 수다
    rate = count / (zone.sum() // 255) * 100  # 구역 넓이로 나눈 비율이다
    return count, rate, inside  # 픽셀 수, 비율, 색만 남길 마스크를 돌려준다


save_config(points)  # 13일차 설정에 꼭짓점을 더해 14일차 파일로 저장한다
poly = read_zone()  # 저장한 좌표를 다시 읽어 구역 마스크에 쓴다
rows = []  # 표에 쓸 사진, 구역, 픽셀 수, 비율을 모은다
for name, path in photos.items():  # day 다음에 orange를 같은 구역으로 확인한다
    img = cv2.imread(path)  # 그 사진의 원본을 읽는다
    count, rate, inside = count_vest(img, poly)  # 구역 안 조끼 색 픽셀과 비율을 구한다
    print(f"{name} 위험구역 조끼 색 {count}픽셀 {rate:.1f}%")  # 사진 이름, 픽셀 수, 비율을 출력한다
    overlay = img.copy()  # 반투명 색은 원본과 따로 칠한다
    cv2.fillPoly(overlay, [poly], (0, 0, 255))  # 위험구역 안을 빨강으로 채운다
    view = cv2.addWeighted(overlay, 0.35, img, 0.65, 0)  # 색 35%와 원본 65%를 한 번 섞는다
    cv2.polylines(view, [poly], True, (0, 0, 255), 2)  # 섞은 뒤에 두께 2로 경계를 닫는다
    cv2.putText(view, f"VEST COLOR {rate:.1f}%", (8, 28), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)  # 비율 글자를 화면 위에 적는다
    cv2.imwrite(os.path.join(FOLDER, f"{name}_zone.png"), view)  # 반투명 구역과 경계, 글자가 있는 그림을 저장한다
    cv2.imwrite(os.path.join(FOLDER, f"{name}_color.png"), cv2.bitwise_and(img, img, mask=inside))  # 구역 안 조끼 색만 남긴 그림을 저장한다
    rows.append([name, "위험구역", count, round(rate, 1)])  # 같은 숫자를 표 한 줄로 담는다

with open(os.path.join(FOLDER, "color_log.csv"), "w", newline="", encoding="utf-8") as file:  # 비율 기록을 새 표로 연다
    writer = csv.writer(file)  # 칸 단위로 적는 작성기다
    writer.writerow(["사진", "구역", "조끼색픽셀", "비율"])  # 표의 첫 줄은 항목 이름이다
    writer.writerows(rows)  # 두 사진의 결과를 이어서 적는다
print(f"저장: {sorted(os.listdir(FOLDER))}")  # 폴더에 남은 파일 이름을 정렬해 출력한다
print("[운영 메모] orange 사진의 구역에는 작업자가 없는데 설비 덮개 때문에 비율이 더 높다. 색 비율은 조끼 착용이나 침범의 증가가 아니라 확인할 장면을 고르는 참고값이다.") 
 # 비율 차이만으로 침범이 늘었다고 보면 안 되는 이유를 적는다
