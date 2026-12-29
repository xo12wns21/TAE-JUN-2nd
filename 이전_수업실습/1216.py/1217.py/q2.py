import numpy as np  # 조끼 색의 하한과 상한을 inRange에 넘기려고 불러온다
import cv2  # 조끼 색 마스크를 만들고 몸통 칸 수를 세려고 불러온다

photos = {"day": cv2.imread("data/cctv_day.png"), "orange": cv2.imread("data/cctv_orange.png")}  # 같은 장소를 덮개 없이, 주황 덮개를 씌워 찍은 사진이다
targets = {"day": [{"label": "사람", "box": (60, 106, 22, 94)},
                   {"label": "사람", "box": (190, 148, 18, 69)},
                   {"label": "설비", "box": (235, 145, 60, 55)}],
           "orange": [{"label": "사람", "box": (60, 106, 22, 94)},
                      {"label": "설비 덮개", "box": (245, 163, 40, 28)}]}  # 사진별 탐지 종류와 박스의 가로 시작, 세로 시작, 폭, 높이다


def vest_ratio(mask, box):
    x, y, w, h = box  # 박스의 왼쪽, 위, 폭, 높이를 꺼낸다
    y1 = y + round(h * 0.1)  # 머리 쪽 10%는 조끼가 아니라서 몸통 위만 남긴다
    y2 = y + round(h * 0.7)  # 다리 쪽은 빼고 세로 70%까지만 조끼 구간으로 본다
    crop = mask[y1:y2, x:x + w]  # 사진은 위:아래, 왼쪽:오른쪽으로 몸통만 자른다
    return cv2.countNonZero(crop) / crop.size * 100  # 자른 칸 중 조끼 색인 비율이다


for name, img in photos.items():  # 낮 사진 다음에 주황 덮개 사진을 같은 기준으로 본다
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 주황은 색상과 채도로 나눠야 고를 수 있다
    mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))  # 사진마다 마스크는 한 번만 만들고 박스는 잘라 센다
    print(name)  # 어느 사진의 탐지인지 먼저 적는다
    for target in targets[name]:  # 그 사진의 사람, 설비 박스를 적힌 순서대로 확인한다
        percent = round(vest_ratio(mask, target["box"]))  # 소수 비율을 출력 예처럼 정수 퍼센트로 맞춘다
        if percent >= 60:  # 몸통의 절반을 넘기면 조끼 색이 있다고 본다
            state = "조끼 색 있음"
        elif percent >= 20:  # 일부만 주황이면 착용을 확정하지 못하고 다시 본다
            state = "재확인"
        else:  # 거의 없으면 조끼 색이 없는 박스다
            state = "조끼 색 없음"
        mark = ""  # 사람 박스는 색이 비슷하다는 꼬리표를 붙이지 않는다
        if target["label"] != "사람" and state == "조끼 색 있음":  # 설비가 조끼 색으로 나오면 색만 비슷한 물체다
            mark = " ← 색이 비슷한 물체"
        print(f"{target['label']} {percent}% {state}{mark}")  # 종류, 비율, 판정을 한 줄로 적는다

print("[관리자 보고] 설비 덮개도 조끼와 같은 색으로 잡힙니다. 색상은 참고로만 쓰고 착용 여부는 사람이 확인해야 합니다.")  # 색만으로 착용을 확정할 수 없는 이유를 한 줄로 적는다
