# 슬라이드 20. 실습 - 구역별 막대그래프 (학생용)
#
# ■ 문제  구역별 건수를 막대그래프로 그려 저장하고, 그래프에 들어간 값이 표와 같은지 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - groupby, size, reset_index, sort_values
#   - px.bar(text, title), update_layout, update_traces
#   - fig.write_html, fig.data
#
# ■ 할 일
#   ① 구역별 건수 표를 많은 순서로 만들기
#   ② 막대 위에 건수를 표시하고 축 제목에 단위 쓰기
#   ③ 가장 많은 구역과 비율이 들어간 제목을 코드로 만들기
#   ④ 1위 막대만 주황, 나머지는 회색으로 칠하기
#   ⑤ zone_bar.html로 저장하고 막대 높이의 합이 전체 건수와 같은지 출력
#
# ■ 출력 예
#   제목: A구역이 전체의 44%로 가장 많다
#   막대: {'A구역': 52, 'B구역': 31, 'C구역': 18, '출입구': 12, '구역 미상': 4}
#   합계 확인: True 117
#   저장: True
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import os
import pandas as pd
import plotly.express as px

# 주어진 데이터 (작업장 이벤트 기록 117건)
df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
                 dtype={"작업자번호": str}, parse_dates=["시각"])
FOLDER = os.path.join("safety_note", "day17")
os.makedirs(FOLDER, exist_ok=True)

# 여기에 코드를 작성하세요


# ① 구역별 건수 표를 많은 순서로 만들기
table = df.groupby("구역").size().reset_index(name="건수")   # 구역별로 묶어 행 수를 세고 표로 바꾼다
table = table.sort_values("건수", ascending=False)           # 건수가 많은 구역이 위로 오게 한다

# ③ 가장 많은 구역과 비율이 들어간 제목 만들기
total = len(df)                                              # 전체 이벤트 건수
top_zone = table["구역"].iloc[0]                             # 첫 행이 1위 구역
top_count = table["건수"].iloc[0]                            # 1위 구역의 건수
title = f"{top_zone}이 전체의 {top_count / total * 100:.0f}%로 가장 많다"

# ② 막대 위에 건수 표시, 축 제목에 단위 쓰기
fig = px.bar(table, x="구역", y="건수", text="건수", title=title)
fig.update_layout(xaxis_title="구역", yaxis_title="이벤트 건수(건)")
fig.update_traces(textposition="outside", cliponaxis=False)  # 숫자를 막대 위에 두고 잘리지 않게 한다

# ④ 1위 막대만 주황, 나머지는 회색
colors = ["orange" if zone == top_zone else "lightgray" for zone in table["구역"]]
fig.update_traces(marker_color=colors)                       # 막대 순서대로 색을 넣는다

# ⑤ 저장하고, 그래프에 들어간 값이 전체 건수와 같은지 확인
path = os.path.join(FOLDER, "zone_bar.html")
fig.write_html(path)

bars = {zone: int(count) for zone, count in zip(fig.data[0].x, fig.data[0].y)}  # 그래프에서 다시 꺼낸 값
bar_sum = sum(bars.values())                                 # 막대 높이의 합

print("제목:", fig.layout.title.text)
print("막대:", bars)
print("합계 확인:", bar_sum == total, bar_sum)
print("저장:", os.path.exists(path))
