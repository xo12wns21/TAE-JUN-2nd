# # < 실습. Canny와 윤곽선 비교 >
# # 목표: 같은 사진에서 Canny 경계와 윤곽선을 각각 구해, 알 수 있는 것과 알 수 없는 것을 비교한다
# # 사용할 것: cv2.medianBlur, cv2.Canny, cv2.threshold, cv2.findContours, cv2.contourArea,
# #           cv2.boundingRect, cv2.drawContours, np.hstack, cv2.cvtColor(GRAY2BGR)
# # ① 사진을 흑백으로 읽어 중앙값 블러 적용
# # ② Canny(100, 200)로 경계 픽셀 수 출력
# # ③ 임계값 200으로 이진화하고 윤곽선을 찾아 영역마다 넓이와 사각형 출력
# # ④ 왼쪽은 Canny, 오른쪽은 윤곽선을 그린 사진으로 이어 붙여 저장
# # ⑤ 물체의 개수와 위치를 알려면 어느 쪽을 써야 하는지 한 줄로 출력
# # 확인: Canny 경계 3146픽셀, 윤곽선 3개 (창문 1개, 안전모 2개)

# # ■ 출력 예
# #   Canny 경계 픽셀: 3146
# #   윤곽선: 3 개
# #     넓이 91.0 사각형 (192, 150, 12, 10)
# #     넓이 135.5 사각형 (63, 108, 14, 12)
# #     넓이 2663.0 사각형 (230, 10, 70, 40)
# #   정리: Canny는 경계의 모양을 보여 주고, 개수·넓이·위치는 윤곽선으로 구한다.
# #
# # ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

# import numpy as np                                  # 사진을 가로로 이어 붙일 때 쓴다 (np.hstack)
# import cv2                                          # 사진 읽기, 블러, Canny, 윤곽선 기능을 쓴다

# # 주어진 데이터
# img = cv2.imread("data/cctv_noise.png")                          # 컬러로 읽는다 (윤곽선을 색깔로 그릴 바탕)
# gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)   # 흑백으로 읽는다 (계산용)

# # ① 중앙값 블러로 흰 점 잡음을 지운다
# blur = cv2.medianBlur(gray, 5)                      # 주변 5x5칸의 가운데 값으로 바꿔 점 잡음만 사라지게 한다

# # ② Canny로 경계를 찾고 경계 픽셀 수를 센다
# edges = cv2.Canny(blur, 100, 200)                   # 밝기가 확 바뀌는 곳만 흰색(255)으로 남긴다
# print("  Canny 경계 픽셀:", cv2.countNonZero(edges))  # 흰 칸의 수 = 경계 픽셀 수

# # ③ 이진화하고 윤곽선을 찾아 덩어리마다 넓이와 사각형을 출력한다
# _, bw = cv2.threshold(blur, 200, 255, cv2.THRESH_BINARY)                        # 200보다 밝으면 흰색, 아니면 검은색
# contours, _ = cv2.findContours(bw, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)  # 흰 덩어리의 바깥 테두리만 찾는다
# print("  윤곽선:", len(contours), "개")             # 찾은 덩어리 수 = 물체 수
# for c in contours:                                  # 덩어리를 하나씩 꺼내 본다
#     area = cv2.contourArea(c)                       # 테두리 안쪽의 넓이를 구한다
#     rect = cv2.boundingRect(c)                      # 덩어리를 감싸는 사각형 (x, y, 가로, 세로)
#     print(f"    넓이 {area:.1f} 사각형 {rect}")      # 넓이는 소수 한 자리까지 출력한다

# # ④ 왼쪽 Canny, 오른쪽 윤곽선 그림을 이어 붙여 저장한다
# left = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)      # 흑백(1채널)을 3채널로 바꿔야 컬러 사진과 붙일 수 있다
# right = img.copy()                                  # 원본 컬러 사진을 복사해 그 위에 그린다
# cv2.drawContours(right, contours, -1, (0, 0, 255), 2)          # 모든 윤곽선(-1)을 빨간색, 두께 2로 그린다
# cv2.imwrite("canny_vs_contour.png", np.hstack([left, right]))  # 두 사진을 가로로 붙여 파일로 저장한다

# # ⑤ 결론 한 줄
# print("  정리: Canny는 경계의 모양을 보여 주고, 개수·넓이·위치는 윤곽선으로 구한다.")  # 개수·위치는 윤곽선이 알려 준다
