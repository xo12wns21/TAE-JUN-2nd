# < 종합 실습 4번 >
import os  # 잘린 사진을 넣을 폴더를 만들려고 불러온다
import cv2  # 원본에서 화면 밖 탐지를 잘라 저장하려고 불러온다

img = cv2.imread("data/cctv_day.png")  # 원본 320×240 화면
DETECT_W = 640  # AI 탐지 좌표가 나온 화면 가로
danger = (180, 130, 310, 225)  # 원본 기준 위험구역의 왼쪽, 위, 오른쪽, 아래
detections = [{"label": "사람", "score": 0.93, "box": (120, 212, 44, 188)}, {"label": "사람", "score": 0.88, "box": (380, 296, 36, 136)}, {"label": "설비", "score": 0.81, "box": (464, 286, 132, 118)}, {"label": "사람", "score": 0.41, "box": (280, 120, 30, 80)}, {"label": "사람", "score": 0.77, "box": (600, 360, 80, 160)}]  # 640 화면의 라벨, 신뢰도, x, y, 폭, 높이

height, width = img.shape[:2]  # 원본 세로, 가로
scale = DETECT_W / width  # 640을 320으로 줄이는 배율. 복원할 때 나눈다
zx1, zy1, zx2, zy2 = danger  # 위험구역 안인지 비교할 경계
os.makedirs("evidence", exist_ok=True)  # 화면 밖으로 나간 탐지를 저장할 폴더
intrusion = 0  # 위험구역에 발이 들어간 사람 수

for number, det in enumerate(detections, start=1):  # 제외된 탐지도 번호를 유지한다
    if det["score"] < 0.5:  # 신뢰도 0.5 미만은 판정하지 않는다
        print(f"탐지 {number} 제외: 신뢰도 낮음 ({det['score']})")
        continue
    if det["label"] != "사람":  # 사람이 아닌 탐지는 침범 대상이 아니다
        print(f"탐지 {number} 제외: 사람 아님 ({det['label']})")
        continue
    x, y, w, h = det["box"]  # 640 화면의 시작 좌표와 폭, 높이
    x1, y1 = round(x / scale), round(y / scale)  # 시작점을 원본 좌표로 나눈다
    x2, y2 = round((x + w) / scale), round((y + h) / scale)  # 끝점은 시작에 크기를 더한 뒤 나눈다
    outside = x1 < 0 or y1 < 0 or x2 > width or y2 > height  # 원본 밖으로 나간 좌표만 나중에 저장한다
    x1, y1 = max(0, x1), max(0, y1)  # 왼쪽과 위가 음수면 화면 가장자리로 당긴다
    x2, y2 = min(width, x2), min(height, y2)  # 오른쪽과 아래가 화면보다 크면 마지막 칸에 맞춘다
    if outside:  # 맞춘 뒤에 원본에서 자른다
        cv2.imwrite(f"evidence/detect_{number}.png", img[y1:y2, x1:x2])
    foot_x, foot_y = (x1 + x2) // 2, y2  # 발은 박스 아래쪽 가운데다
    state = "침범" if zx1 <= foot_x < zx2 and zy1 <= foot_y < zy2 else "정상"  # 오른쪽과 아래 경계는 포함하지 않는다
    intrusion += state == "침범"  # 침범일 때만 인원 수에 더한다
    print(f"탐지 {number}: ({x1}, {y1}, {x2}, {y2}) 발 ({foot_x}, {foot_y}) {state}")

print(f"[관리자 보고] 위험구역 안 작업자 {intrusion}명. 설비 정지 상태와 출입 승인 여부를 확인하세요.")  # 침범 인원과 조치 내용을 한 줄로 보고한다
