# 슬라이드 20. 실습 - 밝기 보정 화면 만들기 (학생용)
#
# ■ 문제  사진과 밝기 값을 받아 결과 사진과 설명을 보여 주고, 너무 밝아져 하얗게 된 픽셀이 얼마나 되는지 알린다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Blocks, gr.Image, gr.Slider, gr.Button, gr.Textbox
#   - button.click, slider.release
#   - astype, np.clip, mean, None 확인
#
# ■ 할 일
#   ① 밝기를 더하는 함수 : 결과 사진과 설명 글을 함께 반환
#   ② 설명에 평균 밝기 변화와 하얗게 된 픽셀의 비율(%) 넣기
#   ③ 사진이 없으면 결과를 비우고 안내 문구 반환
#   ④ 사진, 슬라이더, 버튼, 결과 사진, 설명을 배치하고 버튼과 슬라이더에 함수 연결
#   ⑤ 화면을 켜기 전에 주간·야간 사진으로 함수부터 시험
#
# ■ 출력 예
#   data/cctv_night.png +60: 평균 밝기 45 → 105, 하얗게 된 픽셀 0.0%
#   data/cctv_day.png +60: 평균 밝기 137 → 194, 하얗게 된 픽셀 3.9%
#   data/cctv_day.png +100: 평균 밝기 137 → 229, 하얗게 된 픽셀 24.4%
#   사진 없음: (None, '사진을 먼저 올려 주세요')
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import cv2
import numpy as np
import gradio as gr

# 주어진 데이터 (작업장 사진과 시험할 밝기 값)
def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
    return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)

tests = [("data/cctv_night.png", 60), ("data/cctv_day.png", 60), ("data/cctv_day.png", 100)]

# ①②③ 밝기를 더하고 결과 사진과 설명을 함께 돌려주는 함수
def brighten(image, value):
    if image is None:                                  # 사진이 없으면 결과를 비우고 안내
        return None, "사진을 먼저 올려 주세요"
    total = image.astype(int) + value                  # uint8은 255를 넘으면 0으로 돌아가므로 int로 바꿔 더하기
    result = np.clip(total, 0, 255).astype(np.uint8)   # 0~255로 자르고 다시 사진 형식으로
    white = (result.mean(axis=2) == 255).mean() * 100  # R, G, B가 모두 255인 픽셀의 비율(%)
    text = (f"평균 밝기 {image.mean():.0f} → {result.mean():.0f}, "
            f"하얗게 된 픽셀 {white:.1f}%")             # 보정 전후 평균과 비율을 한 줄로
    return result, text                                # 결과 사진과 설명을 함께 반환

# ④ 화면 배치와 연결
with gr.Blocks(title="밝기 보정") as app:
    photo = gr.Image(label="사진", type="numpy")       # 사진을 올리는 칸 (RGB 배열로 전달)
    level = gr.Slider(-100, 100, value=0, step=5, label="밝기")  # 더할 밝기 값
    button = gr.Button("밝기 보정")                    # 실행 버튼
    output = gr.Image(label="결과 사진")               # 결과 사진 칸
    info = gr.Textbox(label="설명")                    # 설명 글 칸
    button.click(brighten, [photo, level], [output, info])    # 버튼을 누르면 실행
    level.release(brighten, [photo, level], [output, info])   # 슬라이더를 놓으면 실행

if __name__ == "__main__":
    # ⑤ 화면을 켜기 전에 함수부터 시험
    for path, value in tests:
        _, message = brighten(read_rgb(path), value)   # 사진은 버리고 설명만 받기
        print(f"{path} {value:+d}: {message}")
    print("사진 없음:", brighten(None, 0))             # 사진이 없을 때 시험
    app.launch(inbrowser=True)                         # 화면을 켜고 브라우저 창을 자동으로 열기
