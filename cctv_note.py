import os
import numpy as np
import matplotlib.pyplot as plt


def save_gray(path, img):
    """흑백 배열을 0=검정, 255=흰색 기준으로 PNG 저장"""
    plt.imsave(path, img, cmap="gray", vmin=0, vmax=255)


def paint_frame():
    # 실행할 때마다 같은 바닥이 나오게 난수 시작값을 42로 고정한다
    np.random.seed(42)
    # 바닥은 95 이상 106 미만이고, 화면 크기는 세로 60·가로 80이다
    frame = np.random.randint(95, 106, size=(60, 80)).astype(np.uint8)
    # 설계표 순서상 통로는 바닥 다음이라 25~34행 전체를 160으로 덮는다
    frame[25:35, :] = 160
    # 통로 다음 위험구역은 40~57행, 50~77열이라 60으로 덮는다
    frame[40:58, 50:78] = 60
    # 작업자 1은 통로 위에 있으므로 통로보다 나중에 칠해야 160에 덮이지 않는다
    frame[27:33, 10:14] = 240
    # 작업자 2는 위험구역 안이라 구역보다 나중에 칠해야 60에 덮이지 않는다
    frame[44:50, 60:64] = 240
    return frame


def copy_danger_roi(frame):
    # 끝 번호는 슬라이스에서 빠지므로 57행·77열까지 넣으려면 58·78이다
    y1, y2, x1, x2 = 40, 58, 50, 78
    # 판정과 저장은 원본과 분리해야 해서 위험구역만 잘라 복사한다
    roi = frame[y1:y2, x1:x2].copy()
    return roi, y1, y2, x1, x2


def judge_worker(roi, limit):
    # 작업자는 구역 안에서 가장 밝은 칸으로 찾는다
    brightest = int(roi.max())
    # 기준 230 이상이면 위험구역 안에서 작업자를 발견한 것이다
    if brightest >= limit:
        verdict = "위험구역 안 작업자 감지"
    else:
        verdict = "위험구역 안 작업자 없음"
    return brightest, verdict


def draw_danger_border(frame, y1, y2, x1, x2):
    # 원본 밝기는 남기고, 테두리는 표시용 사본에만 그린다
    marked = frame.copy()
    # 위변과 아래변. 아래는 빠지는 끝 때문에 y2-1(57행)이다
    marked[y1, x1:x2] = 255
    marked[y2 - 1, x1:x2] = 255
    # 왼쪽변과 오른쪽변. 오른쪽은 x2-1(77열)이다
    marked[y1:y2, x1] = 255
    marked[y1:y2, x2 - 1] = 255
    return marked


def save_day11(frame, marked, roi):
    # 11일차 그림은 safety_note/day11에 모은다
    folder = os.path.join("safety_note", "day11")
    # 폴더가 없어도 만들고, 이미 있으면 그대로 쓴다
    os.makedirs(folder, exist_ok=True)
    # 원본, 테두리 표시본, 위험구역을 흑백 PNG로 저장한다
    save_gray(os.path.join(folder, "frame.png"), frame)
    save_gray(os.path.join(folder, "frame_marked.png"), marked)
    save_gray(os.path.join(folder, "danger_roi.png"), roi)
    # 예시처럼 파일 이름을 알파벳 순으로 돌려준다
    return sorted(os.listdir(folder))


def print_report(frame, roi, brightest, limit, verdict, edge, marked_edge, saved):
    # 배열은 세로·가로 순이라, 화면 문장에서는 가로를 앞에 둔다
    height, width = frame.shape
    # 칸 수는 세로와 가로를 곱한 전체 픽셀 수다
    print(f"화면: 가로 {width} × 세로 {height}, {frame.dtype}, 칸 {height * width}개")
    # 잘라 낸 크기, 가장 밝은 값, 판정 기준을 한 줄로 적는다
    print(f"위험구역: {roi.shape}, 가장 밝은 값 {brightest}, 기준 {limit}")
    # 기준과 비교해 만든 판정 문장을 출력한다
    print("판정:", verdict)
    # 같은 테두리 칸이 원본은 60, 표시본은 255인지 비교한다
    print(f"원본 테두리 자리: {edge} / 표시본: {marked_edge}")
    # 저장된 파일 이름 목록을 보여 준다
    print("저장:", saved)
    # 기준을 작업자 밝기 240에 맞춘 이유와, 밝기만으로 오인될 대상을 남긴다
    print(
        "[운영 메모] 기준 230은 작업자 밝기 240에 맞춘 값이다. "
        "흰 안전모, 조명 반사도 230을 넘으면 작업자로 오인할 수 있다."
    )


def run_day11():
    # 작업자 240보다 낮고 통로 160·구역 60보다는 높은 기준이다
    limit = 230
    # 바닥, 통로, 위험구역, 작업자 순서로 화면을 칠한다
    frame = paint_frame()
    # 위험구역 위치와 잘린 복사본을 함께 받는다
    roi, y1, y2, x1, x2 = copy_danger_roi(frame)
    # 가장 밝은 값이 230 이상인지로 작업자 유무를 판정한다
    brightest, verdict = judge_worker(roi, limit)
    # 표시용 사본에만 위험구역 테두리 255를 그린다
    marked = draw_danger_border(frame, y1, y2, x1, x2)
    # frame, frame_marked, danger_roi를 day11 폴더에 저장한다
    saved = save_day11(frame, marked, roi)
    # 테두리 왼쪽 위 칸으로 원본 60과 표시본 255를 비교해 출력한다
    print_report(frame, roi, brightest, limit, verdict, int(frame[y1, x1]), int(marked[y1, x1]), saved)


run_day11()
