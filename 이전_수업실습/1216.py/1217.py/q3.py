import numpy as np  # 꼭짓점 평균과 흰 범례를 만들려고 불러온다
import cv2  # 구역 색, 경계, 번호, 범례 글자를 그리려고 불러온다

img = cv2.imread("data/cctv_day.png")  # 안내도를 올릴 주간 원본이다
zones = [{"name": "DANGER", "color": (0, 0, 255),
          "points": [[180, 130], [290, 130], [310, 150], [310, 225], [180, 225]]},
         {"name": "PATH", "color": (0, 160, 0), "points": [[0, 103], [170, 103], [170, 205], [0, 205]]},
         {"name": "WINDOW", "color": (200, 100, 0), "points": [[230, 10], [300, 10], [300, 50], [230, 50]]}]  # 이름, BGR 색, 꼭짓점이다

view = img.copy()  # 원본은 두고 색을 섞을 화면만 복사한다
overlay = view.copy()  # 세 구역을 먼저 칠한 뒤 한 번만 섞으려고 층을 나눈다
for zone in zones:  # 색이 번지지 않게 섞기 전에 세 구역을 모두 칠한다
    poly = np.array(zone["points"], dtype=np.int32)  # fillPoly는 정수 꼭짓점을 받는다
    cv2.fillPoly(overlay, [poly], zone["color"])  # 그 구역 안만 지정한 색으로 채운다
view = cv2.addWeighted(overlay, 0.35, view, 0.65, 0)  # 색 35%와 원본 65%를 한 번만 섞는다

for number, zone in enumerate(zones, start=1):  # 번호는 적힌 순서대로 1, 2, 3이다
    poly = np.array(zone["points"], dtype=np.int32)  # 경계와 번호 위치에 같은 꼭짓점을 쓴다
    center = poly.mean(axis=0)  # 번호는 꼭짓점 좌표의 평균 자리에 둔다
    cx, cy = int(center[0]), int(center[1])  # 평균이 정수라 원 중심으로 그대로 쓴다
    cv2.polylines(view, [poly], True, zone["color"], 2)  # 섞은 뒤에 두께 2로 경계를 닫는다
    cv2.circle(view, (cx, cy), 9, zone["color"], -1)  # 번호가 보이도록 구역 색 원을 채운다
    cv2.putText(view, str(number), (cx - 4, cy + 4), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 255, 255), 1)  # 원 안에 흰 번호를 적는다
    blank = np.zeros(img.shape[:2], np.uint8)  # 넓이만 세려고 검은 마스크를 만든다
    cv2.fillPoly(blank, [poly], 255)  # 같은 다각형 안을 흰색으로 채운다
    area = int(blank.sum() // 255)  # 흰 칸 수가 그 구역의 넓이다
    print(f"{number} {zone['name']} 번호 위치 ({cx}, {cy}) 넓이 {area}")  # 번호, 이름, 위치, 넓이를 출력한다

height, width = view.shape[:2]  # 범례 폭을 화면 가로에 맞춘다
legend = np.full((60, width, 3), 255, dtype=np.uint8)  # 높이 60의 흰 범례판이다
slot = width // len(zones)  # 세 구역 이름을 가로로 나누어 놓는다
for number, zone in enumerate(zones, start=1):  # 범례도 같은 번호 순서로 적는다
    x = 6 + (number - 1) * slot  # 각 항목의 왼쪽 시작점이다
    cv2.rectangle(legend, (x, 20), (x + 16, 40), zone["color"], -1)  # 색 칸으로 구역 색을 보여 준다
    cv2.putText(legend, f"{number} {zone['name']}", (x + 20, 36), cv2.FONT_HERSHEY_SIMPLEX, 0.4, (0, 0, 0), 1)  # 번호와 영문 이름을 적는다
guide = np.vstack([view, legend])  # 화면 아래에 범례를 이어 붙인다
cv2.imwrite("zone_map.png", guide)  # 번호와 범례가 있는 안내도를 저장한다
print(f"안내도: {img.shape} → {guide.shape}")  # 붙이기 전과 후의 크기를 출력한다
