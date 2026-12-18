# import cv2

# # 주어진 데이터
# gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)
# helmets = [(63, 108, 77, 120), (192, 150, 204, 160)]   # 안전모 두 개 (x1, y1, x2, y2)
# floor = (20, 215, 150, 235)                            # 아무것도 없는 바닥

# # 안전모 두 개의 전체 칸 수: 14x12 + 12x10 = 288칸
# total = sum((x2 - x1) * (y2 - y1) for x1, y1, x2, y2 in helmets)

# # ① 원본·가우시안(5x5)·중앙값(5) 세 장을 이름과 함께 딕셔너리에 담는다
# images = {
#     "원본": gray,                                  # 블러 없음
#     "가우시안": cv2.GaussianBlur(gray, (5, 5), 0),  # 주변을 가중 평균해서 부드럽게
#     "중앙값": cv2.medianBlur(gray, 5),              # 주변 25칸의 가운데 값으로 흰 점 제거
# }

# passed = []                                        # 조건을 통과한 (블러, 임계값) 조합
# # ② 사진 3장 x 임계값 3개를 이중 for문으로 돌며 이진화한다
# for name, img in images.items():
#     for t in (160, 200, 240):
#         _, bw = cv2.threshold(img, t, 255, cv2.THRESH_BINARY)   # t보다 밝으면 흰색(255)

#         # ③ 안전모 영역의 흰 칸 수, 바닥 영역에서 잘못 잡힌 흰 칸 수를 센다
#         found = sum(cv2.countNonZero(bw[y1:y2, x1:x2]) for x1, y1, x2, y2 in helmets)
#         x1, y1, x2, y2 = floor
#         noise = cv2.countNonZero(bw[y1:y2, x1:x2])
#         print(f"  {name} {t}: 안전모 {found} / {total}, 바닥 {noise}")

#         # ④ 안전모를 90% 이상 찾고 바닥 잡음이 0인 조합만 모은다
#         if found >= total * 0.9 and noise == 0:
#             passed.append((name, t))

# # ⑤ 통과한 조합과 블러 없이 이진화했을 때의 문제를 출력한다
# print("  통과:", passed)
# # print("  정리: 블러 없이 이진화하면 흰 점 잡음이 임계값과 상관없이 그대로 남는다.")