# 준비작동식 스프링클러 작동 및 화재경보 시뮬레이션 화면
# 실행: python app.py  →  브라우저에서 http://127.0.0.1:7860

import gradio as gr
import plotly.graph_objects as go

import simulator as sim

GREEN, ORANGE, RED = "#1b7f3b", "#b85c00", "#c62828"     # 정상 / 작동 / 화재·경보
ICONS = {GREEN: "●", ORANGE: "▲", RED: "■"}               # 색을 구분하기 어려워도 알 수 있게 모양도 쓴다


# ---------------------------------------------------------------- 화면 조각
def make_card(title, value, color):
    """설비 하나의 상태 카드를 만든다."""
    return (f'<div style="flex:1 1 190px;border-radius:10px;padding:12px 16px;background:{color};color:white">'
            f'<div style="font-size:14px;color:white">{title}</div>'
            f'<div style="font-size:22px;font-weight:700;color:white">{ICONS[color]} {value}</div></div>')


def make_header(state):
    """현재 시뮬레이션 상태를 한 줄로 보여 준다."""
    return f"### 시뮬레이션 상태: {state['진행상태']}  |  경과 시간: {state['경과시간']}초"


def make_cards(state):
    """설비별 상태 카드. 정상은 녹색, 작동은 주황색, 화재·경보는 빨간색이다."""
    normal_status = {"화재감지기": "정상", "준비작동식 밸브": "폐쇄", "2차 측 배관": "물 공급 전",
                     "스프링클러 헤드": "폐쇄", "방수": "대기", "유수신호": "없음"}
    alarm_status = {"화재": "없음", "화재감지기 경보": "대기", "유수경보": "대기"}

    cards = make_card("현재 온도", f"{state['온도']}℃", RED if state["화재"] == "발생" else GREEN)
    for device, normal in normal_status.items():
        cards += make_card(device, state[device], GREEN if state[device] == normal else ORANGE)
    for device, normal in alarm_status.items():
        cards += make_card(device, state[device], GREEN if state[device] == normal else RED)
    return f'<div style="display:flex;flex-wrap:wrap;gap:10px">{cards}</div>'


def make_stage_bar(state):
    """여섯 단계 중 지금 어디까지 왔는지 보여 준다."""
    now = sim.get_stage(state)
    boxes = ""
    for number, name in enumerate(sim.STAGES):
        if number == now:
            style, mark = f"background:{ORANGE if now else GREEN};color:white;font-weight:700", "▶ "
        elif number < now:
            style, mark = "background:#d9dde3;color:#222", "✓ "
        else:
            style, mark = "background:#f4f5f7;color:#5a5f66", ""
        boxes += (f'<div style="flex:1 1 130px;text-align:center;border-radius:8px;padding:8px;{style}">'
                  f'{mark}{number + 1}. {name}</div>')
    return f'<div style="display:flex;flex-wrap:wrap;gap:6px">{boxes}</div>'


def make_chart(state, settings):
    """온도 변화 선과 설비가 작동한 시점을 그린다."""
    times = [time for time, _ in state["온도기록"]]
    temperatures = [temperature for _, temperature in state["온도기록"]]
    chart = go.Figure()
    chart.add_scatter(x=times, y=temperatures, mode="lines", name="온도",
                      line={"color": "#2a78d6", "width": 2}, hovertemplate="%{x}초 · %{y}℃<extra></extra>")

    # 주요 작동 시점을 점으로 표시한다
    labels = {"화재 감지": "감지기 작동", "밸브 개방": "밸브 개방", "헤드 개방": "헤드 개방",
              "방수 시작": "방수 시작", "유수신호 발생": "유수신호"}
    events = [log for log in state["이력"] if log["이벤트명"] in labels]
    chart.add_scatter(x=[log["경과(초)"] for log in events], y=[log["온도"] for log in events],
                      mode="markers", name="설비 작동 시점",
                      marker={"color": "#333333", "size": 10, "line": {"color": "white", "width": 2}},
                      text=[labels[log["이벤트명"]] for log in events],
                      hovertemplate="%{text}<br>%{x}초 · %{y}℃<extra></extra>")

    for name in ["감지기_작동_온도", "헤드_작동_온도"]:
        chart.add_hline(y=settings[name], line={"color": "#8a8f98", "width": 1, "dash": "dash"},
                        annotation_text=f"{name.replace('_', ' ')} {settings[name]}℃",
                        annotation_position="top left")

    top = max(max(temperatures), settings["헤드_작동_온도"], settings["감지기_작동_온도"]) + 15
    chart.update_layout(title="온도 변화와 설비 작동 시점", template="plotly_white", height=380,
                        font={"color": "#333333"}, legend={"orientation": "h", "y": -0.25},
                        margin={"l": 50, "r": 20, "t": 50, "b": 40})
    chart.update_xaxes(title="경과 시간(초)", range=[0, max(60, times[-1])])
    chart.update_yaxes(title="온도(℃)", range=[min(0, settings["초기_온도"]), top])
    return chart


def show(state, settings, auto):
    """상태를 저장하고, 화면의 모든 칸을 현재 상태로 바꾼다."""
    if not sim.save_new_logs(state):
        gr.Warning("operation_log.csv가 다른 프로그램에서 열려 있어 저장하지 못했습니다. 닫으면 다음 동작 때 저장합니다.")
    running = state["진행상태"] == "진행 중"
    return (state, settings, make_header(state), make_cards(state), make_stage_bar(state),
            make_chart(state, settings), sim.make_history_table(state),
            gr.Button(interactive=state["진행상태"] == "대기"),     # 화재 발생
            gr.Button(interactive=state["화재"] == "발생"),         # 화재 종료
            gr.Button(interactive=running),                         # 시뮬레이션 진행
            gr.Timer(active=running and auto))                      # 자동 진행


# ---------------------------------------------------------------- 버튼에 연결할 함수
def click_fire(state, settings, auto):
    sim.start_fire(state)
    return show(state, settings, auto)


def click_stop(state, settings, auto):
    sim.stop_fire(state)
    return show(state, settings, auto)


def click_next(state, settings, auto):
    sim.next_step(state, settings)
    return show(state, settings, auto)


def change_auto(state, settings, auto):
    return show(state, settings, auto)


def click_reset(state, settings, auto):
    """설정 파일을 다시 읽고 처음 상태로 되돌린다."""
    if state is not None:
        sim.save_new_logs(state)                       # 저장하지 못한 이력이 있으면 한 번 더 저장해 본다
    try:
        settings = sim.load_settings()
    except (OSError, ValueError) as error:             # 파일이 없거나 값이 잘못된 경우
        if settings is None:                           # 처음 켤 때는 쓸 설정이 없으므로 멈춘다
            raise gr.Error(f"설정을 읽지 못했습니다: {error}")
        gr.Warning(f"설정을 읽지 못해 이전 설정을 그대로 씁니다: {error}")
    return show(sim.make_initial_state(settings), settings, auto)


# ---------------------------------------------------------------- 화면 배치
with gr.Blocks(title="준비작동식 스프링클러 시뮬레이션") as demo:
    state = gr.State()                                 # 설비 상태(접속한 사람마다 따로 가진다)
    settings = gr.State()                              # settings.json 내용

    gr.Markdown("# 준비작동식 스프링클러 작동 및 화재경보 시뮬레이션\n"
                "교육·시연용 가상 시뮬레이션이며 실제 소방시설을 제어하지 않습니다.")
    header = gr.Markdown()
    cards = gr.HTML()
    gr.Markdown("### 현재 작동 단계")
    stage_bar = gr.HTML()

    with gr.Row():
        fire_button = gr.Button("화재 발생", variant="stop")
        stop_button = gr.Button("화재 종료")
        next_button = gr.Button("시뮬레이션 진행 (한 단계)", variant="primary")
        reset_button = gr.Button("초기화")
    auto = gr.Checkbox(True, label="자동 진행 (1초마다 한 단계)")

    chart = gr.Plot(show_label=False)
    history = gr.Dataframe(label="작동 이력", interactive=False)
    timer = gr.Timer(1, active=False)

    inputs = [state, settings, auto]
    outputs = [state, settings, header, cards, stage_bar, chart, history,
               fire_button, stop_button, next_button, timer]
    # 같은 concurrency_id를 쓰면 버튼과 자동 진행이 겹치지 않고 차례로 실행된다
    options = {"concurrency_id": "simulation", "concurrency_limit": 1, "show_progress": "hidden"}
    demo.load(click_reset, inputs, outputs, **options)
    fire_button.click(click_fire, inputs, outputs, **options)
    stop_button.click(click_stop, inputs, outputs, **options)
    next_button.click(click_next, inputs, outputs, **options)
    reset_button.click(click_reset, inputs, outputs, **options)
    auto.change(change_auto, inputs, outputs, **options)
    timer.tick(click_next, inputs, outputs, **options)


if __name__ == "__main__":
    demo.launch(share=True)
