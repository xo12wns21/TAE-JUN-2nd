import cv2  # 크기 변경, 좌우 반전, 180도 회전에 필요한 함수를 불러온다

img = cv2.imread("data/cctv_day.png")  # 낮 CCTV 사진을 읽어 좌표 계산의 기준으로 삼는다
x, y = 70, 112  # 원본 화면에서 작업자 안전모가 있는 가로, 세로 위치
h, w = img.shape[:2]  # shape는 세로, 가로 순서라 반전 공식에 맞게 이름을 바꿔 담는다
print(f"원본: ({x}, {y}) {img[y, x]}")  # 배열은 행이 먼저라 y, x 순서로 안전모 색을 출력한다

ratio = 640 / w  # 배율은 새 가로를 원래 가로로 나눈 값이다
new_h = round(h * ratio)  # 세로는 같은 배율을 곱해 화면 비율을 유지한다
big = cv2.resize(img, (640, new_h))  # 가로 640 화면으로 사진을 키운다
big_x, big_y = round(x * ratio), round(y * ratio)  # 키운 만큼 안전모 좌표도 배율을 곱해 옮긴다
print(f"640 화면: ({big_x}, {big_y}) {big[big_y, big_x]}")  # 키운 화면의 안전모 칸 색을 출력한다

flip = cv2.flip(img, 1)  # 1은 좌우 반전이다. 상하가 아니라 좌우만 뒤집는다
flip_x, flip_y = w - 1 - x, y  # 가로는 오른쪽 끝에서 같은 거리로 가고, 세로는 그대로다
same_flip = (flip[flip_y, flip_x] == img[y, x]).all()  # 색 세 칸이 전부 원본과 같은지 한 번에 확인한다
print(f"좌우 반전: ({flip_x}, {flip_y}) {same_flip}")  # 반전된 좌표와 원본 픽셀 비교 결과를 출력한다

turn = cv2.rotate(img, cv2.ROTATE_180)  # 사진을 180도 돌려 위아래, 좌우가 모두 바뀌게 한다
turn_x, turn_y = w - 1 - x, h - 1 - y  # 180도에서는 가로와 세로 모두 반대 끝으로 이동한다
same_turn = (turn[turn_y, turn_x] == img[y, x]).all()  # 돌아간 칸의 색이 원본 안전모와 완전히 같은지 본다
print(f"180도 회전: ({turn_x}, {turn_y}) {same_turn}")  # 회전된 좌표와 원본 픽셀 비교 결과를 출력한다

back_x, back_y = round(big_x / ratio), round(big_y / ratio)  # 키운 좌표를 배율로 나누면 원본 위치로 돌아온다
print(f"640 → 원본: {(back_x, back_y) == (x, y)}")  # 되돌린 점이 원래 (70, 112)인지 확인한다

back_flip = (w - 1 - flip_x, flip_y)  # 반전 공식을 한 번 더 적용하면 가로가 원위치로 돌아온다
print(f"반전 → 원본: {back_flip == (x, y)}")  # 되돌린 반전 좌표가 원본과 같은지 확인한다

back_turn = (w - 1 - turn_x, h - 1 - turn_y)  # 180도 공식도 한 번 더 적용하면 가로, 세로가 모두 원위치다
print(f"180도 → 원본: {back_turn == (x, y)}")  # 되돌린 회전 좌표가 원본과 같은지 확인한다
