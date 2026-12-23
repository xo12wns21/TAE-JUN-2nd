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

