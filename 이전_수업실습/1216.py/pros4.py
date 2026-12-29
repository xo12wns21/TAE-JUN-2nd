# 12월 23일 오늘의 강의 시작

#  막대그래프 그리기
# import os
# import pandas as pd
# import plotly.express as px
 
# df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
#                  dtype={"작업자번호": str}, parse_dates=["시각"])
# table = df.groupby("구역").size().reset_index(name="건수")
# table = table.sort_values("건수", ascending=False)         # 많은 순서로
 
# fig = px.bar(table, x="구역", y="건수", text="건수",       # 표, 가로축, 세로축, 글자
#              title="구역별 이벤트 건수 (2026-11-02 ~ 11-13)")
# fig.update_traces(textposition="outside", cliponaxis=False)  # 숫자를 막대 위에
# os.makedirs("out", exist_ok=True)
# fig.write_html("out/zone_bar.html")                        # 브라우저로 여는 파일
# fig.show()

# print("막대 순서:", list(fig.data[0].x))
# print("막대 높이:", [int(v) for v in fig.data[0].y])
# print("높이 합계:", int(sum(fig.data[0].y)))

# df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
#                  dtype={"작업자번호": str}, parse_dates=["시각"])
# table = df.groupby("구역").size().reset_index(name='건수')
# table = table.sort_values("건수", ascending=False)  
# fig = px.bar(table, x="구역", y="건수", text="건수",       # 표, 가로축, 세로축, 글자
#              title="구역별 이벤트 건수 (2026-11-02 ~ 11-13)")
# fig.update_traces(textposition="outside", cliponaxis=False)  # 숫자를 막대 위에
# fig.show()

# 선그래프 그리기
# import os
# import pandas as pd
# import plotly.express as px

# df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
# dtype={"작업자번호": str}, parse_dates=["시각"])
# hour = df.groupby(df["시각"].dt.hour).size()
# full = hour.reindex(range(24), fill_value=0) # 0건인 시간도 넣기
# table =pd.DataFrame({"시": full.index, "건수": full.values})

# fig = px.line(table, x="시", y="건수", markers=True,   # markers : 점도 함께
# title="시간대별 이벤트 건수")
# fig.update_xaxes(dtick=2) # 눈금을 2시간마다
# fig.update_yaxes(rangemode="tozero") # 세로축은 0부터
# os.makedirs("out", exist_ok=True)
# fig.write_html("out/hour_line.html")
# print("점 개수:", len(fig.data[0].x), "/ 합계:", int(sum(fig.data[0].y)))
# fig.show() # 이 명령어를 넣으면 화면이 보임

# df=pd.DataFrame({'dept':['a','b','a','a','b','a']
#               ,'kind':['p1','p2','p2','p2','p2','p2']
#               ,'jumsu':[100,200,100,20,30,50]})

# result=pd.pivot_table(data=df, index= "dept",  
#                    columns="kind" , values="jumsu",
#                    aggfunc="mean")
# print(result)

# """
#  df.groupby(by=['dept','kind'])['jumsu'].mean()
# """

# 종합 실습 ② 근무조별 유형 비교 그래프
# 실행 위치: safety 폴더 (data/events.csv를 읽는다)
# import os
# import pandas as pd
# import plotly.express as px

# 주어진 데이터
# df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
#                  dtype={"작업자번호": str}, parse_dates=["시각"])
# FOLDER = os.path.join("safety_note", "day17")
# os.makedirs(FOLDER, exist_ok=True)
# ORDER = ["오전조", "오후조", "야간조"]
# COLORS = {"안전모 미착용": "#5B75F5", "위험구역 침범": "#F2992E", "출입 미승인": "#2E9E7A", "유형 미상": "#B8BDC9"}

# ① 근무조 열 추가: 모두 야간조로 채운 뒤 오전·오후 시간만 바꾼다
# hour = df["시각"].dt.hour
# df["근무조"] = "야간조"
# df.loc[(hour >= 6) & (hour <= 13), "근무조"] = "오전조"
# df.loc[(hour >= 14) & (hour <= 21), "근무조"] = "오후조"

# ② 근무조·유형별 건수 표
# table = df.groupby(["근무조", "유형"]).size().reset_index(name="건수")

# ③ 근무조 안에서 차지하는 비율(%): transform은 근무조 합계를 행마다 붙여 준다
# table["조합계"] = table.groupby("근무조")["건수"].transform("sum")
# table["비율"] = (table["건수"] / table["조합계"] * 100).round(1)

# ④ 막대그래프: 유형별로 색을 나누고 근무조 순서를 고정한다
# fig = px.bar(table, x="근무조", y="건수", color="유형", text="건수",
#              barmode="group",                          # 막대를 나란히 놓기
#              category_orders={"근무조": ORDER, "유형": list(COLORS)},
#              color_discrete_map=COLORS,
#              hover_data=["비율"],                       # 마우스를 올리면 비율도 표시
#              title="근무조별 이벤트 유형 비교")
# fig.update_traces(textposition="outside", cliponaxis=False)  # 숫자를 막대 위에
# path = os.path.join(FOLDER, "shift_kind.html")
# fig.write_html(path)

# ⑤ 근무조마다 1위 유형 출력: 최댓값과 같은 행을 모두 골라 동점도 표시한다
# for shift in ORDER:
#     part = table[table["근무조"] == shift]
#     top = part[part["건수"] == part["건수"].max()]
#     names = " · ".join(top["유형"])
#     tie = " 동점" if len(top) > 1 else ""
#     first = top.iloc[0]                                # 동점이면 건수와 비율이 같다
#     print(f"{shift} {first['조합계']}건: {names} {first['건수']}건{tie} ({first['비율']}%)")

# 검산: 그래프 막대 높이의 합계가 전체 건수와 같아야 한다
# graph_total = int(sum(sum(bar.y) for bar in fig.data))
# print(f"그래프 합계: {graph_total} / 전체: {len(df)} / 저장: {os.path.exists(path)}")

# ⑥ 건수가 가장 적은 근무조는 비율을 조심해서 읽어야 한다
# counts = df["근무조"].value_counts()
# print(f"정리: {counts.idxmin()}는 {counts.min()}건뿐이라 한두 건만 달라져도 비율이 크게 바뀐다.")

# fig.show()   # 그래프를 바로 보려면 맨 앞의 #을 지운다

# 종합 실습 ④ 인원 대비 발생률과 피벗 표
# 실행 위치: safety 폴더 (data/events.csv, data/zone_info.csv를 읽는다)
# import os
# import pandas as pd
# import plotly.express as px

# # 주어진 데이터
# df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
#                  dtype={"작업자번호": str}, parse_dates=["시각"])
# FOLDER = os.path.join("safety_note", "day17")
# os.makedirs(FOLDER, exist_ok=True)
# info = pd.read_csv("data/zone_info.csv", encoding="utf-8-sig")       # 구역, 작업, 인원

# # ① 구역별 건수에 작업과 인원을 결합: how="left"라서 인원 정보가 없는 구역도 남는다
# count = df.groupby("구역").size().reset_index(name="건수")
# table = count.merge(info, on="구역", how="left")

# # ② 건수 순위와 10명당 건수를 구하고, 10명당 건수가 많은 순서로 출력
# table["건수 순위"] = table["건수"].rank(ascending=False, method="min").astype(int)
# table["10명당"] = (table["건수"] / table["인원"] * 10).round(1)
# rate = table[table["인원"].notna()].sort_values("10명당", ascending=False)
# print(rate[["구역", "작업", "인원", "건수", "건수 순위", "10명당"]].to_string(index=False))

# # ③ 한쪽 표에만 있는 구역 찾기
# no_info = table.loc[table["인원"].isna(), "구역"].tolist()             # 이벤트는 있는데 인원 정보가 없다
# no_event = info.loc[~info["구역"].isin(df["구역"]), "구역"].tolist()   # 인원 정보는 있는데 이벤트가 없다
# print("인원 정보 없음:", no_info)
# print("이벤트 없음:", no_event)

# # ④ 구역·시간대 피벗 표: 시를 4로 나눈 몫에 4를 곱하면 묶음의 시작 시가 된다 (예: 10시 → 8)
# start = df["시각"].dt.hour // 4 * 4
# df["시간대"] = start.map(lambda h: f"{h:02d}~{h + 3:02d}시")
# pivot = df.pivot_table(index="구역", columns="시간대", values="이벤트ID",
#                        aggfunc="count", fill_value=0)                # 기록이 없는 칸은 0
# print(pivot.to_string())

# # ⑤ 피벗 표를 색 지도로 그려 저장
# fig = px.imshow(pivot, text_auto=True,                               # 칸마다 건수 표시
#                 color_continuous_scale="Blues",                      # 건수가 많을수록 진한 파랑
#                 labels={"color": "건수"},
#                 title="구역·시간대별 이벤트 건수")
# path = os.path.join(FOLDER, "heatmap.html")
# fig.write_html(path)
# print(f"피벗 합계: {int(pivot.to_numpy().sum())} / 저장: {os.path.exists(path)}")   # 전체 117건과 같아야 한다

# # ⑥ 건수 1위와 발생률 1위가 다른 이유
# top_count = rate.sort_values("건수", ascending=False).iloc[0]
# top_rate = rate.iloc[0]
# print(f"정리: {top_count['구역']}은 인원이 많아 건수도 많다. "
#       f"인원으로 나누면 {top_rate['구역']}이 가장 높다.")

# fig.show()   # 그래프를 바로 보려면 맨 앞의 #을 지운다

# import numpy as np
# import gradio as gr
 
# def brighten(image, value):                      # 사진, 밝기 값
#     result = image.astype(int) + int(value)      # 넓은 자료형에서 더하고
#     return np.clip(result, 0, 255).astype(np.uint8)     # 0~255로 자른다
 
# with gr.Blocks(title="밝기 보정") as demo:
#     gr.Markdown("# 작업장 사진 밝기 보정")
#     photo = gr.Image(label="원본 사진")
#     level = gr.Slider(-100, 100, value=0, step=5, label="밝기")
#     button = gr.Button("적용", variant="primary")
#     output = gr.Image(label="결과 사진")
 
#     button.click(brighten, inputs=[photo, level], outputs=output)     # 눌렀을 때
#     level.release(brighten, inputs=[photo, level], outputs=output)    # 손잡이를 놓았을 때
 
# sample = np.array([[[10, 120, 240]]], dtype=np.uint8)                 # 픽셀 하나로 시험
# print(sample[0, 0], "→ +40:", brighten(sample, 40)[0, 0], "→ -40:", brighten(sample, -40)[0, 0])
# demo.launch()


# import numpy as np
 
# def brighten(image, value):
#     return np.clip(image.astype(int) + value, 0, 255).astype(np.uint8)
 
# original = np.array([60, 120, 200], dtype=np.uint8)     # 어두운 곳, 중간, 밝은 곳
 
# step = original                                  # 결과를 다음 입력으로 쓴다
# for value in [40, 80, 0]:                        # 슬라이더를 40, 80, 0으로 움직였다
#     step = brighten(step, value)
#     print(f"이어서 계산  밝기 {value:2}: {step}")
 
# for value in [40, 80, 0]:                        # 언제나 원본에서 시작한다
#     print(f"원본에서 계산 밝기 {value:2}: {brighten(original, value)}")

# import os                                              # 파일 경로를 합치기 위해 가져온다
# import sys                                             # 모듈을 찾을 폴더를 추가하기 위해 가져온다

# HERE = os.path.dirname(os.path.abspath(__file__))      # 이 파일이 들어 있는 폴더를 구한다
# ROOT = os.path.dirname(HERE)                           # 상위 폴더인 safety를 구한다
# sys.path.insert(0, os.path.join(ROOT, "data", "data1224"))  # event_stats.py가 있는 폴더를 검색 경로에 넣는다

# import gradio as gr                                    # 화면을 만들기 위해 가져온다
# import event_stats as es                               # 이벤트 읽기와 집계 함수를 가져온다

# events = es.load_events(os.path.join(ROOT, "data", "events.csv"))  # safety 폴더의 이벤트 기록을 읽는다
# view = events[["이벤트ID", "시각", "구역", "유형"]].copy()  # 보여 줄 열만 복사한다
# view = view.sort_values("시각", ascending=False)         # 최근 기록이 위로 오게 정렬한다
# view["시각"] = view["시각"].dt.strftime("%Y-%m-%d %H:%M")  # 초는 빼고 분까지만 보여 준다

# with gr.Blocks(title="이벤트 현황") as demo:             # 화면 전체를 하나의 블록으로 만든다
#     gr.Markdown("# 작업장 이벤트 현황")                 # 화면 제목을 보여 준다
#     with gr.Tab("목록"):                               # 첫 번째 탭에 전체 목록을 둔다
#         gr.Dataframe(view, interactive=False, max_height=400)  # 목록 표를 수정할 수 없게 보여 준다
#     with gr.Tab("구역별 건수"):                         # 두 번째 탭에 구역별 집계를 둔다
#         gr.Dataframe(es.count_by(events, "구역"), interactive=False)  # 구역별 건수 표를 보여 준다

# print("목록", len(view), "줄, 맨 위:", view.iloc[0].tolist())  # 목록 줄 수와 맨 위 행을 확인한다
# demo.launch()                                          # 브라우저에서 화면을 연다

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

#     with gr.Blocks(title="기간 선택") as demo:
#     with gr.Row():
#         start = gr.DateTime("2026-11-02", include_time=False, type="string", label="시작일")
#         end = gr.DateTime("2026-11-13", include_time=False, type="string", label="종료일")
#     button = gr.Button("확인", variant="primary")
#     message = gr.Textbox(label="안내")
#     button.click(check_period, [start, end], message)
# for a, b in [("2026-11-02", "2026-11-06"), ("2026-11-06", "2026-11-02"), ("2026-13-40", "2026-11-06"), (None, "2026-11-06")]:
#     print(a, b, "→", check_period(a, b))
# demo.launch()