# # ■ 출력 예
# #   전체 영역: 24
# #   기준 0: 24개
# #   기준 50: 2개
# #   기준 200: 2개
# #   기준 600: 1개
# #   선택한 기준: 50
# #   1번 넓이 510.0 중심 (198, 177)
# #   2번 넓이 931.0 중심 (70, 145)
# #
# # ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

# import numpy as np
# import cv2

# # 주어진 데이터
# img = cv2.imread("data/cctv_noise.png")
# hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))
# limits = [0, 50, 200, 600]                             # 시험할 면적 기준
# EXPECTED = 2                                           # 사진 속 조끼 수

# # ① 조끼 색 마스크에서 바깥 윤곽선만 찾는다 (흰 점 잡음까지 모두 잡혀 24개)
# contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
# print("  전체 영역:", len(contours))

# # ② 기준마다 넓이가 기준보다 큰 영역만 리스트 컴프리헨션으로 골라 개수를 센다
# passed = {}                                            # 기준 -> 통과한 영역 목록
# for t in limits:
#     passed[t] = [c for c in contours if cv2.contourArea(c) > t]
#     print(f"  기준 {t}: {len(passed[t])}개")          # 600이면 작은 조끼(작업자 2)가 빠진다

# # ③ 작은 기준부터 보다가 처음으로 정확히 2개가 남는 기준을 고른다
# for t in limits:
#     if len(passed[t]) == EXPECTED:
#         best = t
#         break                                          # 가장 작은 값을 찾았으니 멈춘다
# print("  선택한 기준:", best)

# # ④ ⑤ 통과한 영역에 초록 사각형과 번호를 그리고 번호·넓이·중심을 출력한다
# for i, c in enumerate(passed[best], 1):                # 번호를 1부터 매긴다
#     x, y, w, h = cv2.boundingRect(c)                   # 영역을 감싸는 사각형 (x, y, 가로, 세로)
#     cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)                         # 초록 사각형
#     cv2.putText(img, str(i), (x, y - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)  # 사각형 위에 번호
#     print(f"  {i}번 넓이 {cv2.contourArea(c)} 중심 ({x + w // 2}, {y + h // 2})")      # 중심 = 사각형 가운데
# cv2.imwrite("vest_boxes.png", img)                     # 결과 그림 저장