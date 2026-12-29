# # 종합 실습 ⑤ 이벤트 통계 보고서
# # 목표: 구역별 집계표와 시간대별 차트를 만들어 검산하고,
# #       표와 그래프가 한 화면에 나오는 보고서로 저장한다
# # 실행 위치: safety 폴더 (data/events.csv를 읽는다)

# import os
# import pandas as pd
# import plotly.express as px

# # 주어진 데이터
# df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
#                  dtype={"작업자번호": str}, parse_dates=["시각"])
# FOLDER = os.path.join("safety_note", "day17")
# os.makedirs(FOLDER, exist_ok=True)


# def top_kind(kinds):
#     """유형 목록에서 가장 많이 나온 유형 이름을 돌려준다."""
#     return kinds.value_counts().index[0]      # value_counts는 많은 순서로 정렬된다


# def make_zone_table(df):
#     """구역별 건수, 1위 유형, 비율(%) 표를 많은 순서로 만든다."""
#     table = df.groupby("구역").agg(건수=("이벤트ID", "size"),
#                                  가장_많은_유형=("유형", top_kind)).reset_index()
#     table["비율"] = (table["건수"] / len(df) * 100).round(1)
#     return table.sort_values("건수", ascending=False).reset_index(drop=True)


# def make_hour_table(df):
#     """0~23시 24줄 표를 만든다. 기록이 없는 시간은 0건으로 넣는다."""
#     hour = df.groupby(df["시각"].dt.hour).size().reindex(range(24), fill_value=0)
#     return pd.DataFrame({"시": hour.index, "건수": hour.values})


# # ① ② 집계표 만들기
# zone = make_zone_table(df)
# hour = make_hour_table(df)

# # ③ 그래프 만들기
# bar = px.bar(zone, x="구역", y="건수", text="건수", title="구역별 이벤트 건수")
# bar.update_traces(textposition="outside", cliponaxis=False)   # 숫자를 막대 위에
# bar.update_layout(height=400)

# line = px.line(hour, x="시", y="건수", markers=True, title="시간대별 이벤트 건수")
# line.update_xaxes(dtick=2)                 # 눈금은 2시간마다
# line.update_yaxes(rangemode="tozero")      # 세로축은 0부터
# line.update_layout(height=400)

# # ④ 검산: 다섯 합계가 모두 같아야 한다
# totals = [len(df), int(zone["건수"].sum()), int(hour["건수"].sum()),
#           int(sum(bar.data[0].y)), int(sum(line.data[0].y))]
# print("검산 [원본, 구역표, 시간표, 막대, 선]:", totals)

# if len(set(totals)) != 1:                  # 서로 다른 값이 있으면 저장하지 않는다
#     print("[중단] 합계가 서로 달라 보고서를 만들지 않았습니다.")
# else:
#     print(zone.to_string(index=False))

#     # 해석 2줄: 가장 많은 구역과 가장 많은 시간
#     top = zone.iloc[0]
#     peak = hour.loc[hour["건수"].idxmax()]
#     notes = [
#         f"{top['구역']}이 {top['건수']}건({top['비율']}%)으로 가장 많고, "
#         f"주로 {top['가장_많은_유형']}입니다.",
#         f"{peak['시']}시에 {peak['건수']}건으로 가장 많습니다. "
#         "작업 인원과 가동 시간은 반영하지 않은 건수입니다.",
#     ]
#     for note in notes:
#         print("[보고]", note)

#     # 표 저장 (utf-8-sig: 엑셀에서 한글이 깨지지 않게)
#     zone.to_csv(os.path.join(FOLDER, "zone_summary.csv"), index=False, encoding="utf-8-sig")
#     hour.to_csv(os.path.join(FOLDER, "hour_summary.csv"), index=False, encoding="utf-8-sig")

#     # ⑤ 제목, 기간, 해석, 표, 그래프 2개를 HTML 한 파일로 저장
#     period = f"{df['시각'].min():%Y-%m-%d} ~ {df['시각'].max():%Y-%m-%d}"
#     html = f"""<!DOCTYPE html>
# <html lang="ko">
# <head>
# <meta charset="utf-8">
# <title>이벤트 통계 보고서</title>
# <style>
#   body {{ font-family: "Malgun Gothic", sans-serif; margin: 20px; }}
#   table {{ border-collapse: collapse; }}
#   th, td {{ border: 1px solid #ccc; padding: 4px 12px; text-align: center; }}
#   .charts {{ display: flex; }}
#   .charts > div {{ width: 50%; }}
# </style>
# </head>
# <body>
# <h1>이벤트 통계 보고서</h1>
# <p>기간: {period} / 전체 {len(df)}건</p>
# {zone.to_html(index=False)}
# <p>{notes[0]}<br>{notes[1]}</p>
# <div class="charts">
# <div>{bar.to_html(full_html=False)}</div>
# <div>{line.to_html(full_html=False, include_plotlyjs=False)}</div>
# </div>
# </body>
# </html>"""
#     with open(os.path.join(FOLDER, "event_report.html"), "w", encoding="utf-8") as f:
#         f.write(html)

#     print("저장:", ["zone_summary.csv", "hour_summary.csv", "event_report.html"])


# 이게 뭔데
# data={'name':10}

# result=data.get('irum','no-key')
# print(result)
# data=data.get('name','no-key')+1
# print(data)
# # value=data['irum']
# # print(value)
