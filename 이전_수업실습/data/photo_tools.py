# 슬라이드 27. 종합 실습 - ① 사진 처리 함수 모음 (학생용)
#
# ■ 문제  화면 코드 없이 사진만 다루는 함수를 한 파일에 모으고, 다른 파일에서 불러 쓸 수 있게 만든다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - cv2.imread, cvtColor, rectangle, np.clip
#   - json.load, 딕셔너리, 함수, None
#   - if __name__ == '__main__'
#
# ■ 할 일
#   ① read_photo(path) : RGB 사진 반환, 파일이 없으면 None
#   ② adjust(image, brightness, contrast) : 대비를 곱하고 밝기를 더한 뒤 0~255로 자르기
#   ③ load_zones(path) : 구역 좌표와 기준 크기 읽기
#   ④ fit_zone(box, base, image) : 사진 크기에 맞게 좌표 늘리거나 줄이기
#   ⑤ draw_zone(image, box) : 복사본에 구역을 그린 사진과 잘라 낸 사진 반환
#   ⑥ 시험 코드는 파일을 직접 실행할 때만 동작하게 하기
#
# ■ 출력 예
#   data/cctv_night.png → 구역 (180, 130, 310, 225) 크기 130 x 95
#     밝기 45 → 110 / 원본 그대로: True
#   data/cctv_night_640.png → 구역 (360, 260, 620, 450) 크기 260 x 190
#     밝기 45 → 110 / 원본 그대로: True
#   data/none.png → 사진이 없습니다
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • cv2.imread는 파일이 없으면 None을 준다
#   • 늘어난 배수 : 사진 가로 / 기준 가로
#   • 선 두께도 사진 크기에 맞춘다 : max(2, 가로 // 160)
#   • 화면 파일에서는 from photo_tools import adjust
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import json
import cv2
import numpy as np

# 주어진 데이터 (구역 설정 파일과 시험할 사진)
CONFIG = "data/zone_config.json"
PHOTOS = ["data/cctv_night.png", "data/cctv_night_640.png", "data/none.png"]

# 여기에 코드를 작성하세요

# ① 사진을 RGB로 읽기
def read_photo(path):
    image = cv2.imread(path)                              # 파일이 없으면 None을 준다
    if image is None:
        return None
    return cv2.cvtColor(image, cv2.COLOR_BGR2RGB)         # OpenCV의 BGR을 화면용 RGB로


# ② 대비를 곱하고 밝기를 더하기
def adjust(image, brightness, contrast):
    result = image.astype(float) * contrast + brightness  # 255를 넘어도 되는 자료형에서 계산
    return np.clip(result, 0, 255).astype(np.uint8)       # 0~255로 자르고 사진 형식으로


# ③ 구역 좌표와 기준 크기 읽기
def load_zones(path):
    with open(path, encoding="utf-8") as file:            # 한글 구역 이름이 깨지지 않게 연다
        config = json.load(file)
    return config["zones"], config["base_size"]           # {이름: [x1, y1, x2, y2]}, [가로, 세로]


# ④ 구역 좌표를 사진 크기에 맞추기
def fit_zone(box, base, image):
    height, width = image.shape[:2]                       # shape는 세로, 가로 순서
    scale_x = width / base[0]                             # 가로가 늘어난 배수
    scale_y = height / base[1]                            # 세로가 늘어난 배수
    x1, y1, x2, y2 = box
    return (round(x1 * scale_x), round(y1 * scale_y),
            round(x2 * scale_x), round(y2 * scale_y))


# ⑤ 구역을 그린 사진과 잘라 낸 사진 만들기
def draw_zone(image, box):
    x1, y1, x2, y2 = box
    crop = image[y1:y2, x1:x2].copy()                     # 선이 없는 사진에서 자른다 (세로, 가로 순서)
    drawn = image.copy()                                  # 원본이 바뀌지 않게 복사본에 그린다
    thick = max(2, image.shape[1] // 160)                 # 선 두께도 사진 크기에 맞춘다
    cv2.rectangle(drawn, (x1, y1), (x2, y2), (255, 0, 0), thick)  # RGB라서 (255, 0, 0)이 빨강
    return drawn, crop


# ⑥ 시험 코드: 이 파일을 직접 실행할 때만 동작한다
if __name__ == "__main__":
    zones, base = load_zones(CONFIG)
    for path in PHOTOS:
        photo = read_photo(path)
        if photo is None:
            print(f"{path} → 사진이 없습니다")
            continue                                      # 다음 사진으로 넘어간다
        before = photo.copy()                             # 원본이 그대로인지 비교할 사본
        box = fit_zone(zones["위험구역"], base, photo)
        bright = adjust(photo, 20, 2.0)                   # 밝기 +20, 대비 2배
        drawn, crop = draw_zone(photo, box)               # 원본을 직접 넣어 바뀌는지 시험한다
        same = np.array_equal(photo, before)
        print(f"{path} → 구역 {box} 크기 {crop.shape[1]} x {crop.shape[0]}")
        print(f"  밝기 {photo.mean():.0f} → {bright.mean():.0f} / 원본 그대로: {same}")
