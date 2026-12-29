import numpy as np  # 구역 꼭짓점을 fillPoly가 받는 정수 배열로 만들려고 불러온다
import cv2  # 반투명 색, 경계선, 이름 칸을 그리려고 불러온다

img = cv2.imread("data/cctv_day.png")  # 표시를 올릴 주간 원본이다
points = [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]  # 위험구역의 왼쪽 위부터 시계 방향 꼭짓점이다
RED = (0, 0, 255)  # 칠할 색은 BGR 순서라 빨강이 마지막이다


def draw_zone(img, points, label, color):
    view = img.copy()  # 원본 배열은 건드리지 않으려고 표시용 화면을 따로 만든다
    overlay = view.copy()  # 색을 칠하는 층은 섞기 전에 원본 밝기와 분리한다
    poly = np.array([points], dtype=np.int32)  # 같은 꼭짓점을 채우기와 경계선에 같이 쓴다
    cv2.fillPoly(overlay, poly, color)  # 구역 안만 지정한 색으로 채운다
    view = cv2.addWeighted(overlay, 0.3, view, 0.7, 0)  # 색 30%와 원본 70%를 섞어 반투명으로 만든다
    cv2.polylines(view, poly, True, color, 2)  # 섞은 뒤에 두께 2의 실선으로 경계를 닫는다
    (text_w, text_h), baseline = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)  # 이름 칸은 글자 크기만큼만 만든다
    x, y = points[0]  # 이름 칸은 구역 왼쪽 위 꼭짓점에 붙인다
    cv2.rectangle(view, (x, y - text_h - baseline), (x + text_w, y), color, -1)  # 흰 글자가 보이도록 색 배경을 채운다
    cv2.putText(view, label, (x, y - baseline), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)  # 구역 이름을 흰 글자로 적는다
    return view  # 원본이 아닌 관제 화면을 돌려준다


before = img.copy()  # 함수 호출 뒤에도 원본이 같은지 비교할 기준이다
view = draw_zone(img, points, "DANGER", RED)  # 기본 글꼴은 한글을 못 그려서 위험구역 이름을 영문으로 적는다
print(f"원본 유지: {(img == before).all()}")  # 함수가 받은 원본 배열이 바뀌지 않았는지 확인한다
print(f"구역 안 (225, 180): {before[180, 225]} → {view[180, 225]}")  # 가로 225, 세로 180은 구역 안이라 빨강 쪽으로 변한다
print(f"구역 밖 (100, 50): {before[50, 100]} → {view[50, 100]}")  # 가로 100, 세로 50은 구역 밖이라 값이 같아야 한다
cv2.imwrite("zone_view.png", view)  # 경계와 이름이 들어간 관제 화면을 저장한다
