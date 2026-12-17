#  # < 종합 실습 1번 >

# import cv2  # 점검 사진을 흑백으로 읽어 밝기 숫자 하나만 쓰려고 불러온다

# gray = cv2.imread("data/cctv_day.png", cv2.IMREAD_GRAYSCALE)  # 색이 아니라 밝기만 보면 되므로 흑백으로 읽는다
# points = {"안전모": (70, 112), "설비": (260, 180), "창문": (250, 30), "출입문": (112, 280), "비상등": (320, 500)}  # 점검표에 적힌 이름과 가로, 세로 좌표다


# def inside(x, y, w, h):
#     return 0 <= x < w and 0 <= y < h  # 가로가 w거나 세로가 h이면 마지막 칸 밖이라 화면 안이 아니다


# height, width = gray.shape  # 흑백 사진의 shape는 세로, 가로 순서다
# normal_count = 0  # 화면 안에서 밝기를 읽은 정상 지점 수를 센다
# fix_names = []  # 좌표를 고쳐야 하는 지점 이름을 빈 목록에 모은다

# for name, (x, y) in points.items():  # 점검표의 이름과 좌표를 하나씩 검사한다
#     if inside(x, y, width, height):  # 화면 안이면 그 칸의 밝기를 읽는다
#         value = int(gray[y, x])  # 배열은 세로가 먼저라 y, x 순서로 밝기 숫자 하나를 꺼낸다
#         if value >= 200:  # 200 이상이면 밝은 지점이다
#             level = "밝음"
#         elif value < 80:  # 80 미만이면 어두운 지점이다
#             level = "어두움"
#         else:  # 80 이상 200 미만은 중간 밝기다
#             level = "보통"
#         print(f"{name} ({x}, {y}) 밝기 {value} {level}")  # 화면 안 지점의 좌표와 밝기, 판정을 출력한다
#         normal_count += 1  # 밝기를 읽었으므로 정상 지점 수를 하나 올린다
#     elif inside(y, x, width, height):  # 화면 밖이면 가로와 세로를 바꿔 다시 검사한다
#         print(f"{name} ({x}, {y}) 가로·세로 뒤바뀜 의심 → ({y}, {x})")  # 바꾸면 화면 안이면 좌표가 뒤바뀐 것이다
#         fix_names.append(name)  # 수정이 필요한 지점 이름을 목록에 넣는다
#     else:  # 가로와 세로를 바꿔도 화면 밖이면 좌표 자체가 사진 밖이다
#         print(f"{name} ({x}, {y}) 화면 밖")  # 뒤바뀜이 아니라 화면 밖으로 출력한다
#         fix_names.append(name)  # 화면 밖 지점도 수정 목록에 넣는다

# print(f"정상 {normal_count}곳 / 수정 필요: {', '.join(fix_names)}")  # 정상 개수와 고칠 지점 이름을 함께 출력한다
