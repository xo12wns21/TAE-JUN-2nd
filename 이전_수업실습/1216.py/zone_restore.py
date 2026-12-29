# import json  # 구역 좌표를 파일로 저장하고 다시 읽으려고 불러온다
# import cv2  # 화면 크기를 바꾸고 구역 밝기를 읽으려고 불러온다

# img = cv2.imread("data/cctv_day.png")  # 세 화면 크기의 기준이 되는 주간 사진이다
# zones = {"위험구역": [180, 130, 310, 225], "통로": [0, 103, 170, 205]}  # 기준 해상도에서의 두 구역 좌표다
# sizes = [(320, 240), (640, 480), (480, 360)]  # 같은 구역을 찾을 화면의 가로, 세보다

# height, width = img.shape[:2]  # 사진의 실제 세로, 가로를 기준 해상도로 쓰기 위해 꺼낸다
# config = {"camera": "data/cctv_day.png", "base_size": [width, height], "zones": zones}  # 카메라, 기준 크기, 구역을 한 딕셔너리에 담는다


# def scale_box(box, base_size, image):
#     view_h, view_w = image.shape[:2]  # 지금 화면의 세로, 가로를 꺼낸다
#     base_w, base_h = base_size  # 저장해 둔 기준 해상도의 가로, 세보다
#     x_ratio = view_w / base_w  # 지금 가로가 기준 가로의 몇 배인지 구한다
#     y_ratio = view_h / base_h  # 지금 세로가 기준 세로의 몇 배인지 구한다
#     x1, y1, x2, y2 = box  # 기준 화면의 왼쪽, 위, 오른쪽, 아래다
#     scaled = [round(x1 * x_ratio), round(y1 * y_ratio), round(x2 * x_ratio), round(y2 * y_ratio)]  # 배율을 곱하고 반올림해 지금 좌표로 만든다
#     return scaled  # 지금 화면에서 같은 구역의 좌표를 돌려준다


# with open("zone_config.json", "w", encoding="utf-8") as file:  # 한글 구역 이름이 깨지지 않게 설정 파일을 연다
#     json.dump(config, file, ensure_ascii=False)  # camera, base_size, zones를 JSON으로 저장한다

# with open("zone_config.json", encoding="utf-8") as file:  # 저장한 파일을 다시 읽어 내용이 같은지 확인한다
#     loaded = json.load(file)  # 파일 안의 JSON을 딕셔너리로 되돌린다

# print(f"설정 파일 확인: {loaded == config}")  # 저장 전과 읽은 뒤가 같은 딕셔너리면 True다

# base_means = {}  # 원본 사진에서 잰 구역 밝기를 이름별로 담아 둔다
# for name, box in loaded["zones"].items():  # 파일에서 읽은 구역만 원본 밝기 기준으로 삼는다
#     x1, y1, x2, y2 = box  # 기준 좌표의 왼쪽, 위, 오른쪽, 아래다
#     base_means[name] = img[y1:y2, x1:x2].mean()  # 원본에서 그 구역을 잘라 평균 밝기를 기억한다

# for width, height in sizes:  # 가로, 세로가 다른 화면 3개를 하나씩 확인한다
#     view = cv2.resize(img, (width, height))  # 주간 사진을 그 화면 크기로 바꾼다
#     print((width, height))  # 지금 보고 있는 화면의 가로, 세로를 출력한다
#     for name, box in loaded["zones"].items():  # 위험구역과 통로를 파일에 저장된 순서로 찾는다
#         scaled = scale_box(box, loaded["base_size"], view)  # 기준 좌표를 지금 화면 좌표로 바꾼다
#         x1, y1, x2, y2 = scaled  # 바꾼 좌표로 지금 화면에서 같은 위치를 자른다
#         mean = view[y1:y2, x1:x2].mean()  # 자른 구역의 평균 밝기다
#         state = "확인 필요" if abs(mean - base_means[name]) >= 2 else "일치"  # 원본과 2 이상 차이 나면 확인이 필요하다
#         print(f"  {name} {scaled} 평균 {mean:.1f} {state}")  # 구역 이름, 좌표, 평균, 판정을 출력한다
