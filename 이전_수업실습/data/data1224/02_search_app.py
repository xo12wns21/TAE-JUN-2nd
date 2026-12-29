# 슬라이드 13. 실습 - 기간·구역·유형으로 검색하기 (학생용)
#
# ■ 문제  조건 네 개를 모두 적용해 목록을 보여 주고, 날짜가 잘못되면 이유를 알려 준다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.DateTime(type='string'), gr.Dropdown, gr.Button
#   - pd.to_datetime(errors='coerce'), pd.isna
#   - es.filter_events, if문, 함수
#
# ■ 할 일
#   ① 자료의 첫날과 마지막 날을 날짜 칸의 처음 값으로 쓰기
#   ② 날짜가 비었거나 잘못되면 표를 비우고 안내 문구 반환
#   ③ 시작일이 종료일보다 늦어도 안내 문구 반환
#   ④ '전체'는 조건 없음으로 바꿔 기간·구역·유형으로 거르기
#   ⑤ 조회 버튼에 연결하고, 조건 다섯 가지로 시험
#
# ■ 출력 예
#   2026-11-02 / 2026-11-13 / 전체 / 전체 → 117건
#   2026-11-02 / 2026-11-06 / A구역 / 전체 → 33건
#   2026-11-07 / 2026-11-08 / 전체 / 전체 → 0건
#   2026-11-13 / 2026-11-02 / 전체 / 전체 → 시작일이 종료일보다 늦습니다
#   11월 2일 / 2026-11-06 / 전체 / 전체 → 날짜를 2026-11-02처럼 적어 주세요
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

# import gradio as gr
# import pandas as pd
# import event_stats as es                               # 주어진 집계 함수 파일

# # 주어진 데이터 (작업장 이벤트 기록 117건)
# events = es.load_events("data/events.csv")
# zones = ["전체"] + sorted(events["구역"].unique())
# kinds = ["전체"] + sorted(events["유형"].unique())
# tests = [("2026-11-02", "2026-11-13", "전체", "전체"), ("2026-11-02", "2026-11-06", "A구역", "전체"),
#          ("2026-11-07", "2026-11-08", "전체", "전체"), ("2026-11-13", "2026-11-02", "전체", "전체"),
#          ("11월 2일", "2026-11-06", "전체", "전체")]

# # 여기에 코드를 작성하세요
# first_day = f"{events['시각'].min():%Y-%m-%d}"          # 자료의 첫날을 날짜 칸 처음 값으로 쓴다
# last_day = f"{events['시각'].max():%Y-%m-%d}"           # 자료의 마지막 날을 날짜 칸 처음 값으로 쓴다
# COLUMNS = ["이벤트ID", "시각", "구역", "유형"]            # 목록에 보여 줄 열만 고른다


# def empty_table():                                     # 잘못된 날짜일 때 이전 표를 비울 0줄 표를 만든다
#     return events.head(0)[COLUMNS]                     # 열 이름만 남기고 기록은 넣지 않는다


# def search(start, end, zone, kind):                    # 날짜·구역·유형으로 목록과 안내를 돌려준다
#     start_day = pd.to_datetime(start, errors="coerce")  # 시작일이 날짜가 아니면 빈 날짜로 바꾼다
#     end_day = pd.to_datetime(end, errors="coerce")      # 종료일이 날짜가 아니면 빈 날짜로 바꾼다
#     if pd.isna(start_day) or pd.isna(end_day):         # 비었거나 잘못된 날짜면 표를 비우고 안내한다
#         return "날짜를 2026-11-02처럼 적어 주세요", empty_table()
#     if start_day > end_day:                            # 시작일이 종료일보다 늦으면 표를 비우고 안내한다
#         return "시작일이 종료일보다 늦습니다", empty_table()
#     zone = None if zone == "전체" else zone            # '전체'는 구역 조건을 쓰지 않는다
#     kind = None if kind == "전체" else kind            # '전체'는 유형 조건을 쓰지 않는다
#     part = es.filter_events(                           # 기간·구역·유형을 모두 적용해 고른다
#         events, start=f"{start_day:%Y-%m-%d}", end=f"{end_day:%Y-%m-%d}", zone=zone, kind=kind)
#     return f"{len(part)}건", part[COLUMNS]             # 건수 문구와 고른 목록을 함께 돌려준다


# with gr.Blocks(title="기간·구역·유형 검색") as demo:    # 검색 화면 전체를 하나의 블록으로 만든다
#     with gr.Row():                                     # 조건 칸 네 개를 한 줄에 나란히 둔다
#         start = gr.DateTime(first_day, include_time=False, type="string", label="시작일")  # 시작일 칸
#         end = gr.DateTime(last_day, include_time=False, type="string", label="종료일")    # 종료일 칸
#         zone = gr.Dropdown(zones, value="전체", label="구역")   # 구역 선택 목록, 처음 값은 전체
#         kind = gr.Dropdown(kinds, value="전체", label="유형")   # 유형 선택 목록, 처음 값은 전체
#     button = gr.Button("조회")                         # 네 조건을 한꺼번에 보내는 조회 버튼
#     message = gr.Textbox(label="조회 결과")            # 건수 또는 날짜 안내를 보여 줄 칸
#     table = gr.Dataframe(interactive=False)            # 검색된 목록을 수정할 수 없게 보여 준다
#     button.click(search, [start, end, zone, kind], [message, table])  # 조회를 누르면 검색 함수를 실행한다


# if __name__ == "__main__":                             # 이 파일을 직접 실행할 때만 시험하고 화면을 켠다
#     for start_text, end_text, zone_name, kind_name in tests:  # 주어진 조건 다섯 가지로 함수를 시험한다
#         result, _ = search(start_text, end_text, zone_name, kind_name)  # 표는 버리고 안내만 받는다
#         print(f"{start_text} / {end_text} / {zone_name} / {kind_name} → {result}")  # 출력 예와 같은 형식으로 보여 준다
#     demo.launch()                                      # 브라우저에서 검색 화면을 연다

print("Hello, World!")