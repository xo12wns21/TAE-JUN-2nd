# # < 커서AI 명령문 정리 >
# # 조건1 : cv2.inRange, np.ones cv2.morphologyEx(MORPH_OPEN, MORPH_CLOSE), cv2.countNonZero, def, for문
# # 조건2 : 할일에 있는 내용 출력
# # 2-1: score(mask) 함수 : 조끼 안에서 찾은 칸 수와 조끼 밖에서 잡힌 칸 수 반환
# # 2-2: OPEN커널 크기 3, 9, 17을 적용해 비교
# # 2-3: CLOSE만 적용했을 때와 OPEN 다음 CLOSE를 적용했을 때 비교
# # 2-4: 커널이 너무 크면 어떤 문제가 생기는 지 결과로 확인
# # 2-5: 가장 좋은 마스크를 clean_mask.png로 저장
# # 조건3 이 밖에 라이브러리나 문법은 사용금지. 데이터 수정금지
# # 조건4 출력은 출력예와 같이 나오도록
# # 확인 : OPEN 3 다음 CLOSE 5는 조끼 1560 / 1560, 조끼 밖 0 - OPEN 17은 조끼를 모두 지운다
# #
# # ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

# import cv2
# import numpy as np
# # 주어진 데이터
# img = cv2.imread("data/cctv_noise.png")                 # 흰 점 잡음이 섞인 컬러 CCTV 사진
# vests = [(60, 120, 80, 170), (190, 160, 206, 195)]      # 조끼 두 벌 (x1, y1, x2, y2)
# TOTAL = 1560                                            # 조끼 두 벌의 전체 칸 수 (20x50 + 16x35)
# # 주황 조끼 색만 255로 남기는 마스크 (HSV로 바꿔야 색 범위로 고를 수 있다)
# hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))
# # 2-1: 조끼 안에서 찾은 칸 수와 조끼 밖에서 잘못 잡힌 칸 수를 돌려준다
# def score(m):
#     found = 0                                           # 조끼 박스 안 흰 칸 수
#     for x1, y1, x2, y2 in vests:                        # 조끼 두 벌을 하나씩 자른다
#         found += cv2.countNonZero(m[y1:y2, x1:x2])      # 사진은 [세로, 가로] 순서로 자른다
#     outside = cv2.countNonZero(m) - found               # 전체 흰 칸에서 조끼 칸을 빼면 조끼 밖 잡음
#     return found, outside
# # 결과 한 줄 출력용 함수 (이름, 마스크를 받아 점수를 찍는다)
# def show(name, m):
#     found, outside = score(m)
#     print(f"  {name}: 조끼 {found} / {TOTAL}, 조끼 밖 {outside}")

# show("원본", mask)                                       # 아무 처리 안 한 마스크 기준값
# # 2-2 / 2-4: OPEN 커널 크기 3, 9, 17 비교 (너무 크면 조끼까지 지워진다)
# for k in (3, 9, 17):
#     opened = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((k, k), np.uint8))  # 깎았다 불려서 작은 점 제거
#     show(f"OPEN {k}", opened)
# # 2-3: CLOSE만 적용 vs OPEN 다음 CLOSE 적용 비교
# kernel5 = np.ones((5, 5), np.uint8)                                             # CLOSE용 5x5 커널
# close_only = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel5)                   # 구멍만 메우고 잡음은 그대로
# show("CLOSE 5", close_only)

# best = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))       # 먼저 작은 흰 점을 지우고
# best = cv2.morphologyEx(best, cv2.MORPH_CLOSE, kernel5)                         # 조끼 안 빈 구멍을 메운다
# show("OPEN 3 -> CLOSE 5", best)
# # 2-5: 가장 좋은 마스크 저장
# cv2.imwrite("clean_mask.png", best)
# print("  저장: clean_mask.png (OPEN 3 -> CLOSE 5)")
# print("  정리: OPEN 커널이 조끼보다 크면 잡음뿐 아니라 조끼까지 지워진다.")  