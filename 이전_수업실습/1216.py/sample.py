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

# import cv2

# img = cv2.imread("data/cctv_day.png")
# mirror = cv2.flip(img, 1) # 좌우 반전
# upside = cv2.flip(img, 0) # 상하 반전
# r180 = cv2.rotate(img, cv2.ROTATE_180) # 180도 회전
# r90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE) # 90도 회전

# print(img.shape, mirror.shape, upside.shape, r180.shape, r90.shape)
# print("좌우 반전 = [:,::-1]",(mirror == img[:,::-1]))
# print("180도 = 좌우 + 상하:",(r180 == cv2.flip(cv2.flip(img, 1), 0)))
# print("180도 = 상하 반전 :",(r180 == upside).all())

#반전하면 점은 어디로 갈까
# import cv2
# img = cv2.imread("data/cctv_day.png")
# h, w = img.shape[:2]
# x, y = 70, 140

# mirror = cv2.flip(img, 1)
# mx = w - 1 - x
# print("좌우 반전 점:", (mx, y), mirror[y, mx]) 

# r180 = cv2.rotate(img, cv2.ROTATE_180)
# rx, ry = w-1-x, h-1-y
# print("180도 회전 점:", (rx, ry), r180[ry, rx])

# print("원본 픽셀:", img[y, x])
# print("한번 더 계산하면:", w-1-mx)