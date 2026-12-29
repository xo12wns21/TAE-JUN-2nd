# < 종합 실습 4번 >
import os  # 화면 밖으로 나간 탐지를 저장할 폴더를 만들려고 불러온다
import cv2  # 원본 사진에서 박스를 잘라 저장하려고 불러온다

img = cv2.imread("data/cctv_day.png")  # 좌표를 되돌릴 원본은 320×240이다
DETECT_W = 640  # 탐지 박스가 나온 화면의 가로 길이
danger = (180, 130, 310, 225)  # 원본 기준 위험구역의 왼쪽, 위, 오른쪽, 아래
detections = [{"label": "사람", "score": 0.93, "box": (120, 212, 44, 188)},
              {"label": "사람", "score": 0.88, "box": (380, 296, 36, 136)},
              {"label": "설비", "score": 0.81, "box": (464, 286, 132, 118)},
              {"label": "사람", "score": 0.41, "box": (280, 120, 30, 80)},
              {"label": "사람", "score": 0.77, "box": (600, 360, 80, 160)}]  # 640 화면의 라벨, 신뢰도, x, y, 폭, 높이

height, width = img.shape[:2]  # 자르기와 가장자리 맞춤에 쓸 원본 세로, 가로
scale = DETECT_W / width  # 640 좌표를 원본으로 되돌리려고 가로 배율을 구한다
zx1, zy1, zx2, zy2 = danger  # 발이 위험구역 안인지 비교할 경계
os.makedirs("evidence", exist_ok=True)  # 화면 밖 탐지를 저장할 폴더가 없으면 만든다
intrusion = 0  # 위험구역에 들어간 작업자 수를 센다

for number, det in enumerate(detections, start=1):  # 제외된 탐지도 같은 번호를 유지하려고 1부터 센다
    if det["score"] < 0.5:  # 신뢰도 0.5 미만은 사람으로 확정할 수 없다
        print(f"탐지 {number} 제외: 신뢰도 낮음 ({det['score']})")  # 제외 이유를 번호와 함께 남긴다
        continue  # 좌표 계산으로 내려가지 않는다
    if det["label"] != "사람":  # 설비를 작업자 침범으로 세면 안 된다
        print(f"탐지 {number} 제외: 사람 아님 ({det['label']})")  # 사람이 아닌 라벨을 이유에 적는다
        continue  # 사람만 위험구역 판정으로 넘긴다
    x, y, w, h = det["box"]  # 640 화면의 시작점과 폭, 높이를 꺼낸다
    x1 = round(x / scale)  # 왼쪽을 원본 좌표로 되돌린다
    y1 = round(y / scale)  # 위를 원본 좌표로 되돌린다
    x2 = round((x + w) / scale)  # 끝점은 시작에 폭을 더한 뒤 나눈다
    y2 = round((y + h) / scale)  # 아래 끝점도 같은 배율로 되돌린다
    outside = x1 < 0 or y1 < 0 or x2 > width or y2 > height  # 되돌린 좌표가 원본 밖으로 나갔는지 먼저 기억한다
    x1 = max(0, x1)  # 왼쪽이 음수면 화면 왼쪽 끝에 맞춘다
    y1 = max(0, y1)  # 위가 음수면 화면 위쪽 끝에 맞춘다
    x2 = min(width, x2)  # 오른쪽이 가로보다 크면 가로 길이에 맞춘다
    y2 = min(height, y2)  # 아래가 세로보다 크면 세로 길이에 맞춘다
    if outside:  # 화면 밖으로 나갔던 탐지만 잘린 사진을 남긴다
        cv2.imwrite(f"evidence/detect_{number}.png", img[y1:y2, x1:x2])  # 맞춘 좌표로 원본을 잘라 저장한다
    foot_x = round((x1 + x2) / 2)  # 발의 가로는 박스 아래쪽 가운데다
    foot_y = y2  # 발의 세로는 박스 아래 끝이다
    if zx1 <= foot_x < zx2 and zy1 <= foot_y < zy2:  # 오른쪽·아래 경계는 사진 자르기처럼 포함하지 않는다
        state = "침범"  # 위험구역 안에 발이 있다
        intrusion += 1  # 관리자 보고에 넣을 인원을 하나 올린다
    else:  # 발이 위험구역 밖이다
        state = "정상"
    print(f"탐지 {number}: ({x1}, {y1}, {x2}, {y2}) 발 ({foot_x}, {foot_y}) {state}")  # 복원 좌표, 발 위치, 판정을 출력한다

print(f"[관리자 보고] 위험구역 안 작업자 {intrusion}명. 설비 정지 상태와 출입 승인 여부를 확인하세요.")  # 침범 인원과 확인할 조치를 한 줄로 보고한다
