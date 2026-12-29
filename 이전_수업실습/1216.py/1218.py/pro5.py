# import numpy as np
# import cv2

# # 주어진 데이터
# photos = {"day": "data/cctv_day.png", "noise": "data/cctv_noise.png", "orange": "data/cctv_orange.png"}
# LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])


# # ① 조끼 색 마스크 → OPEN 3 → CLOSE 5 → 윤곽선
# def find_regions(img, min_area=100):                       # min_area: 기본값 매개변수
#     hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)             # BGR을 HSV로 바꾼다
#     mask = cv2.inRange(hsv, LOWER, UPPER)                  # 조끼 색만 흰색으로
#     mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))    # OPEN 3: 작은 점 잡음 제거
#     mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))   # CLOSE 5: 안쪽 구멍 메우기
#     contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # 바깥 윤곽선 찾기

#     # ② 면적 기준을 통과한 영역만 {'box', 'area'} 딕셔너리로 리스트에 담아 반환
#     regions = []
#     for c in contours:
#         area = cv2.contourArea(c)                          # 영역 넓이
#         if area > min_area:                                # 기준보다 큰 것만 통과
#             regions.append({"box": cv2.boundingRect(c), "area": area})  # (x, y, w, h)와 넓이
#     return regions


# # ③ 세 사진에 같은 설정을 적용해 영역 수와 박스 출력
# results = {}                                               # 사진 이름 -> 영역 리스트
# for name, path in photos.items():
#     results[name] = find_regions(cv2.imread(path))         # 같은 함수·같은 기준 적용
#     print(f"{name}: {len(results[name])}개", [r["box"] for r in results[name]])

# # ④ 주간과 잡음 사진의 박스가 같은지 확인
# day_boxes = [r["box"] for r in results["day"]]             # 주간 사진 박스 목록
# noise_boxes = [r["box"] for r in results["noise"]]         # 잡음 사진 박스 목록
# print("day == noise:", day_boxes == noise_boxes)           # 잡음이 지워졌으면 True

# # ⑤ 조끼가 아닌 영역이 나온 사진과 그 이유
# print("orange: 하나는 조끼가 아니라 같은 주황색인 설비 덮개다")
