# 준비작동식 스프링클러(싱글 인터록) 작동 로직
# - 화면(Gradio) 코드는 없고, 설비가 어떤 조건에서 바뀌는지만 다룬다.
# - 교육용 가상 시뮬레이션이며 실제 소방시설을 제어하지 않는다.

import json
from datetime import datetime
from pathlib import Path

import pandas as pd

FOLDER = Path(__file__).parent                      # 이 파일이 있는 폴더
SETTINGS_FILE = FOLDER / "settings.json"
LOG_FILE = FOLDER / "operation_log.csv"

CSV_COLUMNS = ["날짜 및 시간", "이벤트명", "설비명", "작동 상태", "이벤트 설명"]
HISTORY_COLUMNS = ["발생 시간", "경과(초)", "설비명", "작동 내용", "이전 상태", "변경된 상태"]

STAGES = ["초기 상태", "화재 발생", "감지기 작동", "밸브 개방·충수", "헤드 개방·방수", "유수신호·경보"]


# ---------------------------------------------------------------- 설정
def load_settings():
    # """settings.json을 읽고, 쓸 수 없는 값이 있으면 이유를 알려 준다."""
    with open(SETTINGS_FILE, encoding="utf-8") as file:
        settings = json.load(file)

    names = ["초기_온도", "감지기_작동_온도", "헤드_작동_온도", "온도_상승_속도",
             "최고_온도", "냉각_속도", "배관_충수_시간", "한_단계_시간"]
    for name in names:
        if type(settings.get(name)) not in (int, float):
            raise ValueError(f"settings.json의 '{name}' 값은 숫자여야 합니다.")
    for name in ["온도_상승_속도", "냉각_속도", "배관_충수_시간", "한_단계_시간"]:
        if settings[name] <= 0:
            raise ValueError(f"settings.json의 '{name}' 값은 0보다 커야 합니다.")
    for name in ["감지기_작동_온도", "헤드_작동_온도"]:
        if not settings["초기_온도"] < settings[name] <= settings["최고_온도"]:
            raise ValueError(f"settings.json의 '{name}' 값은 초기 온도보다 높고 최고 온도 이하여야 합니다.")
    return settings


# ---------------------------------------------------------------- 상태
def make_initial_state(settings):
    """모든 설비가 초기 상태인 딕셔너리를 만든다."""
    return {
        "진행상태": "대기",            # 대기 → 진행 중 → 종료
        "경과시간": 0,
        "온도": settings["초기_온도"],
        "화재": "없음",                # 없음 / 발생
        "화재감지기": "정상",          # 정상 / 작동
        "준비작동식 밸브": "폐쇄",     # 폐쇄 / 개방
        "2차 측 배관": "물 공급 전",   # 물 공급 전 / 충수 중 / 충수 완료
        "스프링클러 헤드": "폐쇄",     # 폐쇄 / 개방
        "방수": "대기",                # 대기 / 방수 중
        "유수신호": "없음",            # 없음 / 발생
        "화재감지기 경보": "대기",     # 대기 / 발생
        "유수경보": "대기",            # 대기 / 발생
        "충수시작시간": None,
        "온도기록": [(0, settings["초기_온도"])],   # 그래프용 (경과시간, 온도)
        "이력": [],                    # 작동 이력
        "저장한_개수": 0,              # 이력 중 CSV에 이미 저장한 개수
    }


def change(state, device, new_status, event, description):
    """설비 상태를 바꾸고, 이전/변경 상태를 이력에 남긴다."""
    old_status = state[device]
    state[device] = new_status
    state["이력"].append({
        "날짜 및 시간": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "경과(초)": state["경과시간"],
        "이벤트명": event,
        "설비명": device,
        "작동 상태": new_status,
        "이벤트 설명": description,
        "이전 상태": old_status,
        "온도": state["온도"],
    })


# ---------------------------------------------------------------- 버튼 동작
def start_fire(state):
    """화재 발생 버튼: 대기 상태에서만 화재를 시작한다."""
    if state["진행상태"] != "대기":
        return
    state["진행상태"] = "진행 중"
    change(state, "화재", "발생", "화재 발생", "가상 화재가 시작되었습니다")


def stop_fire(state):
    """화재 종료 버튼: 불만 끈다. 이미 작동한 설비는 초기화 전까지 그대로 둔다."""
    if state["화재"] == "발생":
        change(state, "화재", "없음", "화재 종료", "사용자가 화재를 종료했습니다")


def next_step(state, settings):
    """시뮬레이션을 한 단계 진행한다.

    뒤쪽 설비(유수신호)부터 거꾸로 확인한다. 그래야 한 단계에 하나씩만
    작동해서, 감지기 → 밸브 → 배관 → 헤드 → 방수 → 유수신호 순서가 보인다.
    """
    if state["진행상태"] != "진행 중":
        return
    state["경과시간"] = round(state["경과시간"] + settings["한_단계_시간"], 1)
    update_temperature(state, settings)

    check_flow_signal(state)
    check_discharge(state)
    check_pipe(state, settings)
    check_valve(state)
    check_head(state, settings)
    check_detector(state, settings)
    check_finished(state, settings)


# ---------------------------------------------------------------- 온도
def update_temperature(state, settings):
    """불이 있으면 온도가 오르고, 방수 중이거나 불이 꺼지면 내려간다."""
    seconds = settings["한_단계_시간"]
    if state["화재"] == "발생" and state["방수"] == "대기":
        temperature = min(state["온도"] + settings["온도_상승_속도"] * seconds, settings["최고_온도"])
    else:
        temperature = max(state["온도"] - settings["냉각_속도"] * seconds, settings["초기_온도"])
    state["온도"] = round(temperature, 1)
    state["온도기록"].append((state["경과시간"], state["온도"]))

    if state["화재"] == "발생" and state["방수"] == "방수 중" and state["온도"] <= settings["초기_온도"]:
        change(state, "화재", "없음", "화재 진압", "방수로 온도가 내려가 화재가 진압되었습니다")


# ---------------------------------------------------------------- 설비별 작동 조건
def check_detector(state, settings):
    """감지기: 감지 온도에 도달하면 작동하고 화재감지기 경보를 울린다."""
    if state["화재감지기"] == "정상" and state["온도"] >= settings["감지기_작동_온도"]:
        change(state, "화재감지기", "작동", "화재 감지", f"{state['온도']}℃에서 화재 신호를 보냈습니다")
        change(state, "화재감지기 경보", "발생", "화재경보 발생", "화재감지기 신호에 따른 경보입니다")


def check_valve(state):
    """밸브: 감지기가 작동했을 때만 열린다(싱글 인터록). 헤드는 건드리지 않는다."""
    if state["준비작동식 밸브"] == "폐쇄" and state["화재감지기"] == "작동":
        change(state, "준비작동식 밸브", "개방", "밸브 개방", "화재감지기 신호로 밸브가 열렸습니다")
        change(state, "2차 측 배관", "충수 중", "배관 충수 시작", "2차 측 배관에 물이 들어갑니다")
        state["충수시작시간"] = state["경과시간"]


def check_pipe(state, settings):
    """배관: 밸브가 열리고 충수 시간이 지나면 물이 가득 찬다."""
    if state["2차 측 배관"] == "충수 중":
        if state["경과시간"] - state["충수시작시간"] >= settings["배관_충수_시간"]:
            change(state, "2차 측 배관", "충수 완료", "배관 충수 완료", "2차 측 배관에 물이 가득 찼습니다")


def check_head(state, settings):
    """헤드: 감지기와 상관없이 헤드 자신의 작동 온도에 도달해야 열린다."""
    if state["스프링클러 헤드"] == "폐쇄" and state["온도"] >= settings["헤드_작동_온도"]:
        change(state, "스프링클러 헤드", "개방", "헤드 개방", f"{state['온도']}℃에서 헤드가 열렸습니다")


def check_discharge(state):
    """방수: 헤드가 열려 있고 배관에 물도 차 있어야 물이 나온다."""
    if state["방수"] == "대기" and state["스프링클러 헤드"] == "개방" and state["2차 측 배관"] == "충수 완료":
        change(state, "방수", "방수 중", "방수 시작", "열린 헤드에서 물이 나옵니다")


def check_flow_signal(state):
    """유수신호: 방수로 물이 흐른 다음에 발생하고 유수경보를 울린다."""
    if state["유수신호"] == "없음" and state["방수"] == "방수 중":
        change(state, "유수신호", "발생", "유수신호 발생", "유수검지장치가 물의 흐름을 감지했습니다")
        change(state, "유수경보", "발생", "유수경보 발생", "유수신호에 따른 경보입니다")


def check_finished(state, settings):
    """불이 꺼지고 온도도 내려왔고, 더 작동할 설비가 없으면 끝낸다."""
    if state["화재"] == "발생" or state["온도"] > settings["초기_온도"]:
        return
    valve_waiting = state["화재감지기"] == "작동" and state["준비작동식 밸브"] == "폐쇄"
    pipe_waiting = state["2차 측 배관"] == "충수 중"
    water_waiting = (state["스프링클러 헤드"] == "개방" and state["2차 측 배관"] == "충수 완료"
                     and state["유수신호"] == "없음")
    if not (valve_waiting or pipe_waiting or water_waiting):
        state["진행상태"] = "종료"


def get_stage(state):
    """지금까지 도달한 작동 단계 번호(STAGES의 순서)를 돌려준다."""
    if state["유수신호"] == "발생":
        return 5
    if state["스프링클러 헤드"] == "개방":
        return 4
    if state["준비작동식 밸브"] == "개방":
        return 3
    if state["화재감지기"] == "작동":
        return 2
    if state["진행상태"] != "대기":
        return 1
    return 0


# ---------------------------------------------------------------- 이력
def make_history_table(state):
    """화면에 보여 줄 작동 이력 표를 만든다(최근 이력이 위)."""
    rows = []
    for log in reversed(state["이력"]):
        rows.append([log["날짜 및 시간"], log["경과(초)"], log["설비명"],
                     log["이벤트명"], log["이전 상태"], log["작동 상태"]])
    return pd.DataFrame(rows, columns=HISTORY_COLUMNS)


def save_new_logs(state):
    """아직 저장하지 않은 이력만 CSV 뒤에 덧붙인다. 저장하지 못하면 False."""
    new_logs = state["이력"][state["저장한_개수"]:]
    if not new_logs:
        return True
    is_new_file = not LOG_FILE.exists() or LOG_FILE.stat().st_size == 0
    encoding = "utf-8-sig" if is_new_file else "utf-8"    # 엑셀에서 한글이 깨지지 않게 한다
    try:
        pd.DataFrame(new_logs)[CSV_COLUMNS].to_csv(
            LOG_FILE, mode="a", header=is_new_file, index=False, encoding=encoding)
    except PermissionError:                               # 엑셀로 열어 두면 저장할 수 없다
        return False
    state["저장한_개수"] = len(state["이력"])
    return True
