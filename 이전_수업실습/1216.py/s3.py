# # < 종합 실습 3번 >
# import cv2  # 구역을 잘라 키우고 시트로 저장하려고 불러온다
# import numpy as np  # 흰 구분선과 가로 붙이기에 쓴다

# img = cv2.imread("data/cctv_day.png")  # 구역을 자를 주간 사진
# zones = {"위험구역": (180, 130, 310, 225), 
#          "통로": (0, 103, 170, 205),
#          "창문": (230, 10, 300, 50)}  # 왼쪽, 위, 오른쪽, 아래
# H = 160  # 세 구역을 맞출 높이

# pieces = []  # 키운 구역과 구분선을 붙일 순서대로 담는다
# piece_width = 0  # 구역 가로만 모아 구분선과 더해 본다
# for index, (name, (x1, y1, x2, y2)) in enumerate(zones.items()):  # 적힌 순서대로 자른다
#     crop = img[y1:y2, x1:x2]  # 사진은 세로, 가로 순서라 위:아래, 왼쪽:오른쪽으로 자른다
#     ratio = H / crop.shape[0]  # 배율은 맞출 높이를 원래 세로로 나눈 값이다
#     new_w = round(crop.shape[1] * ratio)  # 가로에도 같은 배율을 곱해 모양 비율을 유지한다
#     resized = cv2.resize(crop, (new_w, H))  # resize는 가로, 세로 순서다
#     print(f"{name} {crop.shape} → {resized.shape}")  # 자르기 전과 키운 뒤 크기를 출력한다
#     if index > 0:  # 첫 구역 앞에는 구분선이 없다
#         pieces.append(np.full((H, 6, 3), 255, dtype=np.uint8))  # 높이 160, 폭 6의 흰 선이다
#     pieces.append(resized)  # 키운 구역을 선 뒤에 놓는다
#     piece_width += new_w  # 구역 가로만 더한다

# sheet = np.hstack(pieces)  # 높이가 같은 조각을 가로로 이어 붙인다
# cv2.imwrite("zone_sheet.png", sheet)  # 채점용 확대 시트 한 장으로 저장한다
# print(f"시트: {sheet.shape}")  # 이어 붙인 시트 크기를 출력한다
# print(f"가로 길이 확인: {sheet.shape[1] == piece_width + 6 * (len(zones) - 1)}")  # 구역 가로 합과 구분선 2개의 합인지 확인한다
