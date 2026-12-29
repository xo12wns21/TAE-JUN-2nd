import cv2  # 점검 지점의 색을 HSV로 읽으려고 불러온다

img = cv2.imread("data/cctv_orange.png")  # 조끼와 설비 덮개가 같이 주황인 사진이다
points = {"안전모": (70, 114), "조끼": (70, 140), "작업 바지": (70, 185),
          "노란 선": (100, 101), "설비 덮개": (265, 175), "통로 바닥": (120, 170)}  # 지점 이름과 가로, 세로 좌표다


def color_name(h, s, v):
    if s < 60:  # 채도가 낮으면 색상 값에 의미가 없으므로 무채색부터 가른다
        return "무채색"
    if v < 50:  # 채도가 있어도 너무 어두우면 색 이름을 붙이지 않는다
        return "어두움"
    if h <= 4 or h >= 170:  # OpenCV 색상은 빨강이 0 근처와 170 이상 양쪽에 있다
        return "빨강"
    if h <= 20:  # 5부터 20까지가 조끼에 해당하는 주황이다
        return "주황"
    if h <= 35:  # 21부터 35까지는 바닥 선의 노랑이다
        return "노랑"
    if 100 <= h <= 130:  # 100부터 130까지는 작업 바지의 파랑이다
        return "파랑"
    return "기타"  # 위 구간에 없으면 따로 이름을 두지 않는다


hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)  # 색 종류와 진하기를 나눠야 이름 규칙에 맞출 수 있다
orange_names = []  # 주황으로 나온 지점 이름만 나중에 한 줄로 잇는다
for name, (x, y) in points.items():  # 점검표에 적힌 순서대로 지점을 읽는다
    h, s, v = hsv[y, x]  # 배열은 세로가 먼저라 y, x 순서로 한 칸의 HSV를 꺼낸다
    color = color_name(int(h), int(s), int(v))  # 정수로 넘겨 채도와 색상 기준과 비교한다
    print(f"{name} ({x}, {y}) H {h} S {s} V {v} → {color}")  # 이름, 좌표, HSV, 색 이름을 한 줄로 적는다
    if color == "주황":  # 조끼와 비슷한 색으로 나온 지점만 모은다
        orange_names.append(name)  # 출력할 때 쉼표로 잇기 위해 리스트에 넣는다

print(f"주황 지점: {', '.join(orange_names)}")  # 주황으로 판정된 지점 이름을 한 줄로 출력한다
print("확인: 설비 덮개는 사람이 아니지만 조끼와 같은 주황으로 판정된다.")  # 사진에서 설비 덮개는 사람이 아니라는 점을 적는다
