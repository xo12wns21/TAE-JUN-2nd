# import cv2
# import numpy as np
# # 주어진 데이터
# img = cv2.imread("data/cctv_noise.png")
# vests = [(60, 120, 80, 170), (190, 160, 206, 195)]     # 조끼 두 벌 (x1, y1, x2, y2)
# methods = {"그대로": [], "블러만": ["median"], "OPEN만": ["open"],
#            "OPEN+CLOSE": ["open", "close"]}
# LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])

# kernel = np.ones((3, 3), np.uint8)                     # 모폴로지용 3x3 커널
# # ① 단계 리스트(steps)에 따라 주황색 마스크 만들기
# def make_mask(img, steps):
#     if "median" in steps:                              # 블러는 색 추출 전에 (컬러 사진에)
#         img = cv2.medianBlur(img, 5)
#     hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
#     mask = cv2.inRange(hsv, LOWER, UPPER)              # 주황색(조끼)만 흰색으로
#     if "open" in steps:                                # 모폴로지는 색 추출 후에 (마스크에)
#         mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)   # 작은 점 제거
#     if "close" in steps:
#         mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)  # 작은 구멍 메우기
#     return mask

# area = sum((x2 - x1) * (y2 - y1) for x1, y1, x2, y2 in vests)   # 조끼 전체 면적 = 1560

# passed = {}                                            # 통과한 방법: 단계 수
# for name, steps in methods.items():
#     mask = make_mask(img, steps)
#  # ② 영역 수(외곽선 개수), 채움 비율, 조끼 밖 픽셀
#     contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
#     inside = sum(cv2.countNonZero(mask[y1:y2, x1:x2]) for x1, y1, x2, y2 in vests)
#     fill = round(inside / area * 100, 1)
#     outside = cv2.countNonZero(mask) - inside
# # ③ 영역 2개, 채움 99% 이상, 조끼 밖 0이면 통과
#     ok = len(contours) == 2 and fill >= 99 and outside == 0
#     if ok:
#         passed[name] = len(steps)
#     print(f"{name}: 영역 {len(contours)}개 채움 {fill}% 조끼 밖 {outside} {'통과' if ok else '-'}")
# # ④ 통과한 방법 중 단계가 가장 적은 것
# print("선택:", min(passed, key=passed.get))

# # ⑤ 블러만 했을 때 남는 문제
# print("정리: 블러만 하면 2×2 주황 얼룩이 일부 남고 조끼 모서리가 둥글게 깎인다.")
