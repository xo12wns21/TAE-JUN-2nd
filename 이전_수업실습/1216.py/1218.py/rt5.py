import cv2, csv, os, json
import numpy as np

# ── 주어진 데이터 ──
FOLDER = os.path.join("safety_note", "day15")
day = cv2.imread("data/cctv_day.png")                       # 320×240
night = cv2.imread("data/cctv_night_640.png")               # 640×480, 같은 구도
orange = cv2.imread("data/cctv_orange.png")                 # 작업자 없이 주황 설비만
LOWER, UPPER = np.array([5, 120, 120]), np.array([20, 255, 255])
GAIN = 3.0                                                  # 밝기 보정 배율

os.makedirs(FOLDER, exist_ok=True)                          # 저장 폴더가 없으면 만들기

# 설정 파일에서 기준 크기(base_size)와 위험구역 꼭짓점 읽기 (json.load)
with open("data/zone_polygon.json", encoding="utf-8") as f:
    config = json.load(f)
base_w = config["base_size"][0]                             # 기준 가로 크기 320
points = np.array(config["polygons"]["위험구역"])             # 320×240 기준 꼭짓점


# ① 사진 크기에 맞게 꼭짓점 × 배율 → 320이든 640이든 같은 위치에 구역이 놓인다
def scale_points(img):
    scale = img.shape[1] / base_w                           # 사진 가로 / 기준 가로 (320→1배, 640→2배)
    return (points * scale).astype(np.int32)


# ② 구역 안 조끼 색 비율(%) 구하기 (OPEN으로 작은 잡음 점 제거 포함)
def vest_ratio(img, pts):
    zone_mask = np.zeros(img.shape[:2], np.uint8)           # 사진과 같은 크기의 검은 판
    cv2.fillPoly(zone_mask, [pts], 255)                     # 구역 안쪽만 흰색으로 채우기
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    vest = cv2.inRange(hsv, LOWER, UPPER)                   # 조끼 색만 흰색
    vest = cv2.morphologyEx(vest, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))  # 작은 점 제거
    in_zone = (vest > 0) & (zone_mask > 0)                  # 조끼 색이면서 구역 안인 픽셀
    return in_zone.sum() / (zone_mask > 0).sum() * 100      # 구역 안 조끼 색 / 구역 넓이 * 100


# ③ 구역을 반투명 빨강으로 표시해서 저장 (배열 * 숫자, np.clip, astype 사용)
def save_zone(img, pts, path):
    overlay = img.copy()
    cv2.fillPoly(overlay, [pts], (0, 0, 255))               # 복사본에 구역을 빨강으로 칠하기
    shown = np.clip(img * 0.6 + overlay * 0.4, 0, 255).astype(np.uint8)  # 원본 60% + 빨강 40%
    cv2.imwrite(path, shown)


# 보정한 야간 사진: 밝기 × 3, 255를 넘는 값은 255로 자르고 다시 uint8로
night_fixed = np.clip(night * GAIN, 0, 255).astype(np.uint8)

# 사진 이름과 사진을 (이름, 사진) 리스트로 정리
photos = [("day", day), ("night", night), ("night_fixed", night_fixed), ("orange", orange)]

ratios = {}                                                 # 이름별 비율 저장 (판정·보고에 사용)
with open(os.path.join(FOLDER, "compare_log.csv"), "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["사진", "크기", "첫꼭짓점", "조끼색비율(%)"])
    for name, img in photos:
        h, w = img.shape[:2]
        pts = scale_points(img)
        ratio = vest_ratio(img, pts)
        ratios[name] = ratio
        save_zone(img, pts, os.path.join(FOLDER, f"{name}_zone.png"))
        writer.writerow([name, f"{w}×{h}", pts[0].tolist(), round(ratio, 1)])
        print(f"{name} {w}×{h} 첫 꼭짓점 {pts[0].tolist()} 조끼 색 {ratio:.1f}%")

# ④ 보정 후 야간 비율이 주간과 0.5%p 안이면 '주간과 비슷', 아니면 '확인 필요'
diff = abs(ratios["night_fixed"] - ratios["day"])
result = "주간과 비슷" if diff <= 0.5 else "확인 필요"
print(f"보정 결과: {result} (차이 {diff:.1f}%p)")

# ⑤ ⑥ 관리자 보고 두 줄
print("[관리자 보고]")
print(f"  야간은 보정 전 {ratios['night']:.1f}%에서 보정 후 {ratios['night_fixed']:.1f}%로 "
      f"주간({ratios['day']:.1f}%)과 비슷해졌습니다. 야간 화면은 밝기 보정이 필요합니다.")
print(f"  작업자가 없는 사진도 {ratios['orange']:.1f}%로 나왔습니다. "
      f"주황색 설비 때문이므로 색 비율만으로 조끼 착용을 확정할 수 없습니다.")
