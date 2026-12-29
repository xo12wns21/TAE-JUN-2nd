# import cv2, csv, os, json
# import numpy as np
# # 주어진 데이터
# FOLDER = os.path.join("safety_note", "day15")                 # 결과를 저장할 폴더
# photos = {"day": "data/cctv_day.png", "noise": "data/cctv_noise.png", "orange": "data/cctv_orange.png"}
# SETTINGS = {"lower": [5, 120, 120], "upper": [20, 255, 255],  # 조끼 색 범위 (H, S, V)
#             "open": 3, "close": 5, "min_area": 100}

# os.makedirs(FOLDER, exist_ok=True)                            # 저장 폴더가 없으면 만들기
# with open("data/zone_polygon.json", encoding="utf-8") as f:   # 설정 파일에서 구역 다각형 읽기
#     zone = np.array(json.load(f)["polygons"]["위험구역"], np.int32)
# # ① 색 마스크를 만들고 OPEN(점 제거) → CLOSE(구멍 메우기)로 정리
# def clean_mask(img, s):
#     hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
#     mask = cv2.inRange(hsv, np.array(s["lower"]), np.array(s["upper"]))      # 조끼 색만 흰색
#     mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((s["open"],) * 2, np.uint8))
#     return cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((s["close"],) * 2, np.uint8))
# # ② 외곽선 중 넓이가 min_area 이상이고 중심이 구역 안에 있는 영역만 [(박스, 넓이)]로 반환
# def find_regions(mask, s):
#     contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
#     regions = []
#     for c in contours:
#         x, y, w, h = cv2.boundingRect(c)                       # 영역을 감싸는 박스
#         area = cv2.contourArea(c)                              # 영역 넓이
#         if area >= s["min_area"] and cv2.pointPolygonTest(zone, (x + w / 2, y + h / 2), False) >= 0:
#             regions.append(((x, y, w, h), area))
#     return regions
# # ③ 구역 경계선(빨강), 영역 사각형(초록), 영역 수를 그려서 저장
# def draw_result(img, regions, path):
#     cv2.polylines(img, [zone], True, (0, 0, 255), 2)
#     for (x, y, w, h), _ in regions:
#         cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
#     cv2.putText(img, f"regions: {len(regions)}", (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
#     cv2.imwrite(path, img)

# strict = SETTINGS.copy()                                      # ⑤ 원본은 그대로 두고 복사본만 수정
# strict["min_area"] = 600
# # ④ region_log.csv(기본 설정 결과), threshold_log.csv(두 기준 비교) 기록
# with open(os.path.join(FOLDER, "region_log.csv"), "w", newline="", encoding="utf-8-sig") as f1, \
#      open(os.path.join(FOLDER, "threshold_log.csv"), "w", newline="", encoding="utf-8-sig") as f2:
#     log, cmp = csv.writer(f1), csv.writer(f2)
#     log.writerow(["사진", "번호", "박스", "넓이", "설정"])
#     cmp.writerow(["사진", "기준100_개수", "기준600_개수"])
#     for name, path in photos.items():
#         img = cv2.imread(path)
#         mask = clean_mask(img, SETTINGS)
#         base, high = find_regions(mask, SETTINGS), find_regions(mask, strict)   # 기본 / 높인 기준
#         draw_result(img, base, os.path.join(FOLDER, f"{name}_regions.png"))
#         for i, (box, area) in enumerate(base, 1):
#             log.writerow([name, i, box, area, SETTINGS])
#         cmp.writerow([name, len(base), len(high)])
#         print(f"{name} 기준 100 → {len(base)}개 {base} / 기준 600 → {len(high)}개")

# print("저장:", sorted(os.listdir(FOLDER)))
# # ⑥ 운영 메모
# print("[운영 메모] 기준을 600으로 높이면 작업자는 놓치고 설비 덮개만 남는다. "
#       "결과와 설정값을 함께 남겨야 왜 잡혔는지, 왜 놓쳤는지 설명할 수 있다.")
