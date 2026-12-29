# 기간 선택 화면
# import pandas as pd
# import gradio as gr
# def check_period(start, end):
#     a = pd.to_datetime(start, errors="coerce")   # 날짜가 아니면 NaT(빈 날짜)
#     b = pd.to_datetime(end, errors="coerce")
#     if pd.isna(a) or pd.isna(b):
#         return "날짜를 2026-11-02처럼 적어 주세요"
#     if a > b:
#         return "시작일이 종료일보다 늦습니다"
#     return f"{a:%Y-%m-%d} ~ {b:%Y-%m-%d} ({(b - a).days + 1}일)"

# with gr.Blocks(title="기간 선택") as demo:  # 화면 전체를 하나의 블록으로 만든다
#     with gr.Row():  # 시작일과 종료일을 한 줄에 나란히 둔다
#         start = gr.DateTime("2026-11-02", include_time=False, type="string", label="시작일")  # 시작일 입력 칸
#         end = gr.DateTime("2026-11-13", include_time=False, type="string", label="종료일")  # 종료일 입력 칸
#     button = gr.Button("확인", variant="primary")  # 기간을 검사하는 버튼
#     message = gr.Textbox(label="안내")  # 검사 결과를 보여 줄 칸
#     button.click(check_period, [start, end], message)  # 버튼을 누르면 check_period를 실행한다
# for a, b in [("2026-11-02", "2026-11-06"), ("2026-11-06", "2026-11-02"), ("2026-13-40", "2026-11-06"), (None, "2026-11-06")]:  # 화면을 켜기 전에 함수부터 시험한다
#     print(a, b, "→", check_period(a, b))  # 시험 날짜와 검사 결과를 출력한다
# demo.launch()  # 브라우저에서 화면을 연다