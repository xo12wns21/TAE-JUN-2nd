# 기획서 10번의 작동 조건을 확인한다.  실행: python test_simulator.py

import tempfile
from pathlib import Path

import pandas as pd

import simulator as sim


def run(settings, steps=500, stop_at=None):
    """화재를 내고 끝까지 진행하면서 매 단계의 규칙을 확인한다."""
    state = sim.make_initial_state(settings)
    sim.start_fire(state)
    for _ in range(steps):
        if stop_at is not None and state["경과시간"] >= stop_at:
            sim.stop_fire(state)
        sim.next_step(state, settings)
        if state["준비작동식 밸브"] == "개방":
            assert state["화재감지기"] == "작동"
        if state["방수"] == "방수 중":
            assert state["스프링클러 헤드"] == "개방" and state["2차 측 배관"] == "충수 완료"
        if state["유수신호"] == "발생":
            assert state["방수"] == "방수 중"
    return state


def names(state):
    return [log["이벤트명"] for log in state["이력"]]


def times(state):
    return {log["이벤트명"]: log["경과(초)"] for log in state["이력"]}


base = sim.load_settings()

# 1. 전체 순서
state = run(base)
assert names(state) == ["화재 발생", "화재 감지", "화재경보 발생", "밸브 개방", "배관 충수 시작", "배관 충수 완료",
                        "헤드 개방", "방수 시작", "유수신호 발생", "유수경보 발생", "화재 진압"], names(state)
when = times(state)
assert when["화재 감지"] < when["밸브 개방"] < when["헤드 개방"] < when["방수 시작"] < when["유수신호 발생"]
assert state["진행상태"] == "종료" and state["온도"] == base["초기_온도"]
print("1. 전체 작동 순서 통과")

# 2. 감지기만 작동하고 불을 끄면: 충수까지만 되고 헤드·방수·유수신호는 없다
state = run(base, stop_at=34)
assert state["2차 측 배관"] == "충수 완료" and state["스프링클러 헤드"] == "폐쇄"
assert state["방수"] == "대기" and state["유수경보"] == "대기" and state["진행상태"] == "종료"
print("2. 헤드 폐쇄 시 방수 없음 통과")

# 3. 감지 전에 불을 끄면: 아무 설비도 작동하지 않는다
state = run(base, stop_at=10)
assert names(state) == ["화재 발생", "화재 종료"] and state["진행상태"] == "종료"
print("3. 감지 전 종료 통과")

# 4. 헤드가 충수보다 먼저 열리면: 충수가 끝난 뒤에 방수된다
state = run({**base, "배관_충수_시간": 60})
when = times(state)
assert when["헤드 개방"] < when["배관 충수 완료"] < when["방수 시작"]
print("4. 충수 전 헤드 개방 통과")

# 5. 헤드만 열리고 감지기가 작동하지 않으면: 밸브가 닫혀 있어 방수되지 않는다
state = run({**base, "감지기_작동_온도": 300, "헤드_작동_온도": 72}, stop_at=100)
assert state["스프링클러 헤드"] == "개방" and state["준비작동식 밸브"] == "폐쇄" and state["방수"] == "대기"
print("5. 밸브 폐쇄 시 방수 없음 통과")

# 6. CSV: 나눠 저장해도 중복이 없고 제목 줄은 하나다 (임시 폴더에서 시험한다)
with tempfile.TemporaryDirectory() as folder:
    sim.LOG_FILE = Path(folder) / "operation_log.csv"
    state = sim.make_initial_state(base)
    sim.start_fire(state)
    for _ in range(100):
        assert sim.save_new_logs(state)
        sim.next_step(state, base)
    sim.save_new_logs(state)
    saved = pd.read_csv(sim.LOG_FILE, encoding="utf-8-sig")
    assert list(saved.columns) == sim.CSV_COLUMNS and list(saved["이벤트명"]) == names(state)
print("6. CSV 저장 통과")
print("모든 확인을 통과했습니다")
