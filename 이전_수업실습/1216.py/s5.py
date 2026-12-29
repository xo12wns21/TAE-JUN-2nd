# < 종합 실습 5번 >
import csv, json, os, cv2

FOLDER = os.path.join("safety_note", "day13")
day = cv2.imread("data/cctv_day.png")  # 구역을 지정할 주간 원본
night = cv2.resize(cv2.imread("data/cctv_night.png"), (640, 480))  # 해상도가 다른 야간 카메라
photos = {"day": day, "night": night}

def select_zone(img):
    h, w = img.shape[:2]
    x, y, bw, bh = cv2.selectROI("위험구역", cv2.resize(img, (w * 2, h * 2)))  # 2배 화면에서 드래그
    cv2.destroyAllWindows()
    if bw == 0 or bh == 0:  # c를 누르면 크기가 0이라 취소
        return None
    return [x // 2, y // 2, (x + bw) // 2, (y + bh) // 2]  # 2배 좌표를 원본으로 줄임

def scale_box(box, base_size, image):
    vh, vw = image.shape[:2]
    bw, bh = base_size
    x1, y1, x2, y2 = box
    return [round(x1 * vw / bw), round(y1 * vh / bh), round(x2 * vw / bw), round(y2 * vh / bh)]  # 가로·세로 배율을 따로 적용

box = select_zone(day)
if box is None:
    print("선택이 취소되었습니다.")
else:
    h, w = day.shape[:2]
    os.makedirs(FOLDER, exist_ok=True)
    path = os.path.join(FOLDER, "zone_config.json")
    with open(path, "w", encoding="utf-8") as file:
        json.dump({"camera": "cctv_day", "base_size": [w, h], "zones": {"위험구역": box}}, file, ensure_ascii=False)
    with open(path, encoding="utf-8") as file:
        loaded = json.load(file)  # 저장한 좌표를 다시 읽어 계산에 쓴다
    rows = []
    for name, image in photos.items():
        scaled = scale_box(loaded["zones"]["위험구역"], loaded["base_size"], image)
        x1, y1, x2, y2 = scaled
        gray = cv2.cvtColor(image[y1:y2, x1:x2], cv2.COLOR_BGR2GRAY)  # 밝기는 흑백으로 계산
        mean, std, bright = gray.mean(), gray.std(), (gray >= 200).mean() * 100  # 밝은 정도는 개수가 아니라 비율
        ih, iw = image.shape[:2]
        print(f"{name} {iw}×{ih} 위험구역 {scaled} 평균 {mean:.1f} 표준편차 {std:.1f} 밝은 픽셀 {bright:.1f}%")
        cv2.imwrite(os.path.join(FOLDER, f"zone_{name}.png"), image[y1:y2, x1:x2])
        rows.append([name, iw, ih, scaled, round(float(mean), 1), round(float(std), 1), round(float(bright), 1)])
    with open(os.path.join(FOLDER, "zone_log.csv"), "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["사진", "가로", "세로", "좌표", "평균", "표준편차", "밝은비율"])
        writer.writerows(rows)
    print(f"저장: {sorted(os.listdir(FOLDER))}")
    print("[운영 메모] 카메라를 교체하면 해상도와 설치 방향을 확인한다. 찍는 위치나 각도가 바뀌면 배율로 복원할 수 없으므로 구역을 다시 지정한다.")
