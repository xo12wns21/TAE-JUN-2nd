# import cv2  # 화면을 키우고, 마우스로 구역을 고르고, 흑백으로 읽으려고 불러온다

# day = cv2.imread("data/cctv_day.png")  # 위험구역을 눈으로 보고 드래그할 주간 사진이다
# photos = {"day": "data/cctv_day.png", "night": "data/cctv_night.png"}  # 같은 좌표로 비교할 주간·야간 파일이다
# SCALE = 2  # 원본이 작아서 테두리를 2배로 키운 뒤 고른다

# height, width = day.shape[:2]  # 세로는 먼저, 가로는 나중이라 키울 크기를 여기서 꺼낸다
# view = cv2.resize(day, (width * SCALE, height * SCALE))  # 주간 사진을 2배로 키워 설비 테두리를 고르기 쉽게 한다
# x, y, w, h = cv2.selectROI("위험구역", view)  # 드래그한 사각형의 시작 좌표와 폭, 높이를 받는다
# cv2.destroyAllWindows()  # 선택이 끝나면 창을 닫아서 통계 출력만 남긴다

# if w == 0 or h == 0:  # 취소하면 폭이나 높이가 0이라 자를 구역이 없다
#     print("선택이 취소되었습니다. 위험구역 테두리를 드래그한 뒤 Enter를 누르세요.")  # 취소했을 때는 안내문만 출력한다
# else:  # 구역을 골랐으면 원본 좌표로 줄이고 주간·야간을 비교한다
#     ox, oy = x // SCALE, y // SCALE  # 키운 좌표를 2로 나눈 몫이 원본의 왼쪽, 위다
#     ow, oh = w // SCALE, h // SCALE  # 폭과 높이도 같은 몫 연산으로 원본 크기로 줄인다
#     x2, y2 = ox + ow, oy + oh  # 자르기 끝은 시작 좌표에 폭과 높이를 더한 오른쪽, 아래다
#     print(f"원본 좌표: [{ox}, {oy}, {x2}, {y2}]")  # 원본 사진 기준 왼쪽, 위, 오른쪽, 아래를 출력한다
#     for name, path in photos.items():  # day 다음 night 순서로 같은 구역의 밝기를 비교한다
#         gray = cv2.imread(path, cv2.IMREAD_GRAYSCALE)  # 색이 아니라 밝기만 필요해서 흑백으로 읽는다
#         zone = gray[oy:y2, ox:x2]  # 배열은 세로가 먼저라 위:아래, 왼쪽:오른쪽으로 자른다
#         mean = zone.mean()  # 자른 구역 밝기의 평균이다
#         std = zone.std()  # 평균에서 밝기가 얼마나 흩어졌는지 표준편차다
#         bright = (zone >= 200).sum()  # 200 이상인 칸만 True로 남긴 뒤 개수를 센다
#         print(f"{name}: 평균 {mean:.1f} 표준편차 {std:.1f} 밝은 픽셀 {bright}")  # 소수 한 자리로 평균과 표준편차를 출력한다
#         cv2.imwrite(f"zone_{name}.png", zone)  # 자른 구역을 zone_day.png, zone_night.png로 저장한다
