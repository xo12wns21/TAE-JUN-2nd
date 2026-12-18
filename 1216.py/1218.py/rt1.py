# import cv2, os, csv

# # 주어진 데이터
# gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)
# helmets = [(63, 108, 77, 120), (192, 150, 204, 160)]   # 안전모 (x1, y1, x2, y2)
# window = (228, 8, 302, 52)                             # 창문
# FOLDER = os.path.join("safety_note", "day15")

# # ① 중앙값 블러: 점 노이즈(소금·후추)를 지워 오검출을 줄이기 위해
# gray = cv2.medianBlur(gray, 5)

# # 안전모 전체 면적 (검출률의 분모)
# area = sum((x2 - x1) * (y2 - y1) for x1, y1, x2, y2 in helmets)

# rows, good = [], []
# # ② 임계값 110~250을 20씩 바꾸며 이진화
# for t in range(110, 251, 20):
#     _, b = cv2.threshold(gray, t, 255, cv2.THRESH_BINARY)

#     # ③ 박스 안 흰 픽셀 수 세기 → 검출률(%) / 오검출 = 전체 - 안전모 - 창문
#     hit = sum(cv2.countNonZero(b[y1:y2, x1:x2]) for x1, y1, x2, y2 in helmets)
#     x1, y1, x2, y2 = window
#     win = cv2.countNonZero(b[y1:y2, x1:x2])
#     rate = round(hit / area * 100, 1)
#     false = cv2.countNonZero(b) - hit - win

#     # ④ 기준: 검출률 90% 이상, 오검출 100픽셀 이하
#     result = "사용 가능" if rate >= 90 and false <= 100 else "제외"
#     if result == "사용 가능":
#         good.append(t)
#     rows.append([t, rate, false, result])
#     print(f"{t} 검출률 {rate}% 오검출 {false} {result}")

# # ⑤ CSV 저장: 폴더가 없으면 만들고, 엑셀 한글 깨짐 방지로 utf-8-sig 사용
# os.makedirs(FOLDER, exist_ok=True)
# with open(os.path.join(FOLDER, "threshold_log.csv"), "w", newline="", encoding="utf-8-sig") as f:
#     w = csv.writer(f)
#     w.writerow(["임계값", "검출률", "오검출", "판정"])
#     w.writerows(rows)

# # 사용 가능한 구간과 가운데 값(밝기 변화에 가장 여유 있음) 출력
# print(f"사용 가능한 구간: {good[0]} ~ {good[-1]}")
# print(f"선택: {good[len(good) // 2]} - 구간의 가운데라 밝기가 조금 변해도 여유가 있다")
