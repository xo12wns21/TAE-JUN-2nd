# import cv2

# img = cv2.imread("data/cctv_day.png")
# print(type(img), img.shape, img.dtype)

# gary =cv2.imread("data/cctv_day.png", cv2.IMREAD_GRAYSCALE)
# print(gary.shape)

# missing = cv2.imread("date/no_such_file.png")
# print(missing)
# if missing is None:
#     print("사진을 읽지 못했습니다. 경로와 파일 이름")
# opencv = B, G, R순서(PIL = R, G, B순서)

# 창만들기
# import cv2
# img = cv2.imread(읽기)("data/cctv_day.png") # 이미지 읽기
# cv2.imshow("CAM-03", img) # 창 이름, 이미지
# key = cv2.waitKey(0) # 0= 키를 누를 때까지 대기, 1000= 1초 대기
# print("누른 키:",chr(key)) # 키 번호 -> 글자
# cv2.destroyAllWindows() # 아무 키나 누르면 모든 창 닫기

# #imwrite 이미지
# import cv2
# import os

# img = cv2.imread("data/cctv_day.png")
# os.makedirs("snapshots", exist_ok=True)

# print(cv2.imwrite("snapshots/cam03.png", img))
# print(cv2.imwrite("snapshots/cam03.jpg", img))

# for name in ["cam03.png", "cam03.jpg"]:
#     path = os.path.join("snapshots", name)
#     back = cv2.imread(path)
#     size = os.path.getsize(path) // 1024 # 파일 크기(KB)
#     print(name, size, "KB / 원본과 같은가", (back == img)) # 원본과 같은가?

# 사진 3장 중 읽힌 것만 증거로 저장하고, 조끼 픽셀의 색 순서를 확인한다
# import os
# import cv2

# # 앞의 둘은 있는 사진이고, 마지막은 없는 파일이라 실패로 걸러야 한다
# files = ["data/cctv_day.png", "data/cctv_night.png", "data/cctv_cam9.png"]
# # 증거 폴더가 없으면 만든다. 이미 있으면 에러 없이 넘어간다
# os.makedirs("evidence", exist_ok=True)
# # cam1, cam2처럼 성공한 사진만 번호를 올리려고 0에서 시작한다
# saved_count = 0
# # 조끼 좌표는 낮 사진 한가운데 사람이다. 읽히면 여기에 담아 둔다
# day_image = None

# for number, path in enumerate(files, start=1):
#     # 경로가 잘못되면 None이 된다. 그래서 shape를 바로 쓰면 안 된다
#     image = cv2.imread(path)
#     if image is None:
#         # 출력: 3. 읽기 실패: data/cctv_cam9.png
#         print(f"{number}. 읽기 실패: {path}")
#         continue
#     # shape는 세로, 가로 순서라 출력은 가로×세로로 바꿔 적는다
#     height, width = image.shape[:2]
#     # 출력: 1. 읽기 성공: data/cctv_day.png 320×240
#     print(f"{number}. 읽기 성공: {path} {width}×{height}")
#     # 실패한 파일은 번호에서 빠지고, 성공한 순서대로 cam1, cam2가 된다
#     saved_count += 1
#     save_path = os.path.join("evidence", f"cam{saved_count}.png")
#     # PNG로 저장해야 다시 읽어도 픽셀이 그대로다
#     cv2.imwrite(save_path, image)
#     # 저장한 파일을 다시 읽어 원본과 칸 단위로 비교한다
#     loaded = cv2.imread(save_path)
#     # == 만 쓰면 칸마다 True/False 배열이 나와서, 전부 같은지 한 번 더 묶는다
#     same = loaded is not None and bool((image == loaded).all())
#     # 출력:    저장 후 원본과 같은가: True
#     print(f"   저장 후 원본과 같은가: {same}")
#     # 조끼가 보이는 낮 사진만 따로 남긴다
#     if path.endswith("cctv_day.png"):
#         day_image = image

# # 배열은 [세로, 가로]라 x=70, y=140은 140행 70열이다
# pixel = day_image[140, 70]
# # OpenCV는 파랑, 초록, 빨강 순서로 한 칸을 저장한다
# blue, green, red = int(pixel[0]), int(pixel[1]), int(pixel[2])
# # 출력: 조끼 파랑 31 초록 119 빨강 242
# print(f"조끼 파랑 {blue} 초록 {green} 빨강 {red}")
# # BGR 사진을 RGB로 바꾸면 같은 칸의 앞뒤 색이 뒤집힌다
# rgb = cv2.cvtColor(day_image, cv2.COLOR_BGR2RGB)
# # 출력: BGR: [ 31 119 242] → RGB: [242 119  31]
# print(f"BGR: {pixel} → RGB: {rgb[140, 70]}")

# (x, y) 칸의 색을 읽고, 가로·세로 박스를 모서리 표기로 바꾼 뒤 화면 안에서만 자른다
import cv2

# 낮 사진이다. 지점과 박스는 이 화면의 좌표다
img = cv2.imread("data/cctv_day.png")
# 이름은 출력에 쓰고, 값은 가로·세로 칸이다. 배열은 행이 세로라 y를 앞에 둔다
points = {"안전모": (70, 112), "조끼": (70, 140), "창문": (250, 30)}
# 왼쪽 위와 가로·세로는 (x, y, w, h)다. 3번은 오른쪽·아래로 화면을 넘어간다
boxes = [(60, 106, 22, 94), (190, 148, 18, 69), (290, 190, 60, 70)]


def to_xyxy(box):
    # 가로·세로 표기를 네 수로 풀어야 모서리로 바꿀 수 있다
    x, y, w, h = box
    # 오른쪽 끝은 시작에 가로를 더한 값이다. 화면 밖이어도 여기서는 그대로 둔다
    x2 = x + w
    # 아래 끝은 시작에 세로를 더한 값이다
    y2 = y + h
    # 왼쪽 위 (x, y)와 오른쪽 아래 (x2, y2)를 한 묶음으로 돌려준다
    return x, y, x2, y2


def crop(image, box):
    # shape는 세로, 가로 순서라 화면 끝을 그 순서로 풀어 둔다
    height, width = image.shape[:2]
    # 넘어온 박스는 이미 모서리 표기다. 화면 밖 값은 아래에서 자른다
    x1, y1, x2, y2 = box
    # 왼쪽이나 위가 0보다 작으면 화면 시작 칸에 붙인다
    x1 = max(0, x1)
    y1 = max(0, y1)
    # 오른쪽이나 아래가 화면보다 크면 마지막 칸 다음에서 끊는다
    x2 = min(width, x2)
    y2 = min(height, y2)
    # 행은 y, 열은 x다. 원본이 바뀌지 않게 그 구역만 복사해 돌려준다
    return image[y1:y2, x1:x2].copy()


# 세 지점을 적힌 순서대로 꺼내 그 칸의 파랑·초록·빨강을 보여 준다
for name, (x, y) in points.items():
    # 배열은 [세로, 가로]라 y행 x열의 한 칸을 읽는다
    pixel = img[y, x]
    # 출력: 안전모 (x=70, y=112) → [247 245 246]
    print(f"{name} (x={x}, y={y}) → {pixel}")

# 박스 번호는 1부터다. 저장 파일 이름도 이 번호를 따른다
for number, box in enumerate(boxes, start=1):
    # 비교에 쓰는 것은 원래 가로·세로뿐이다. 시작 칸은 모서리 표기에 이미 있다
    _, _, w, h = box
    # 화면 밖을 포함한 모서리 표기다. 출력 앞 괄호가 이 값이다
    x1, y1, x2, y2 = to_xyxy(box)
    # 가장자리에 맞춘 뒤 잘라 복사한다
    cropped = crop(img, (x1, y1, x2, y2))
    # 잘린 결과는 세로, 가로, 색 순서다
    size = tuple(cropped.shape)
    # 세로나 가로가 줄었으면 박스가 화면 밖으로 나갔다는 뜻이다
    mark = ""
    if size[0] != h or size[1] != w:
        # 출력 예: ← 화면 밖 잘림
        mark = " ← 화면 밖 잘림"
    # 출력: 박스 1: (60, 106, 82, 200) → (94, 22, 3)
    print(f"박스 {number}: ({x1}, {y1}, {x2}, {y2}) → {size}{mark}")
    # crop1.png부터 자른 사진을 순서대로 저장한다
    cv2.imwrite(f"crop{number}.png", cropped)