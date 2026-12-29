# # < 종합 실습 2번 >
# import cv2  # 뒤집힌 화면을 바로잡으려고 불러온다

# base = cv2.imread("data/cctv_day.png")  # 바르게 설치된 기준 화면
# worker = base[106:200, 60:82]  # 기준 화면의 작업자
# cameras = {"CAM01": ("data/cctv_day.png", "normal", (60, 106, 82, 200)),
#            "CAM02": ("data/cam_mirror.png", "mirror", (238, 106, 260, 200)),    
#            "CAM05": ("data/cam_upside.png", "upside", (238, 40, 260, 134))}  # 경로, 방향, 찾은 좌표


# def fix_view(img, mode):
#     if mode == "mirror":  # 좌우 반전은 한 번 더 뒤집으면 제자리다
#         return cv2.flip(img, 1)
#     elif mode == "upside":  # 180도는 한 번 더 돌리면 제자리다
#         return cv2.rotate(img, cv2.ROTATE_180)
#     return img  # 정상 설치는 그대로 둔다


# def fix_box(box, mode, w, h):
#     x1, y1, x2, y2 = box
#     if mode == "mirror":  # 좌우 반전은 가로만 되돌린다
#         return (w - x2, y1, w - x1, y2)
#     elif mode == "upside":  # 180도는 세로까지 되돌린다
#         return (w - x2, h - y2, w - x1, h - y1)
#     return box  # 정상 화면의 좌표는 그대로다


# def match_result(fixed, box):
#     x1, y1, x2, y2 = box  # 되돌린 좌표로 작업자를 자른다
#     return (fixed == base).all(), (fixed[y1:y2, x1:x2] == worker).all()  # 화면 일치, 작업자 일치를 함께 돌려준다


# for name, (path, mode, box) in cameras.items():  # 카메라 3대를 같은 방식으로 보정한다
#     img = cv2.imread(path)
#     height, width = img.shape[:2]
#     fixed = fix_view(img, mode)  # 화면 방향을 바로잡는다
#     fixed_box = fix_box(box, mode, width, height)  # 좌표도 같은 방식으로 되돌린다
#     same_view, same_worker = match_result(fixed, fixed_box)
#     print(f"{name} {mode}: {box} → {fixed_box}")
#     print(f"  화면 일치 {same_view} / 작업자 일치 {same_worker}")
#     if name == "CAM05":  # 화면만 고치고 원래 좌표로 자르면 작업자가 아니다
#         x1, y1, x2, y2 = box
#         wrong_mean = fixed[y1:y2, x1:x2].mean()

# print(f"좌표를 안 고치면 평균 {wrong_mean:.1f} (작업자 {worker.mean():.1f})")
