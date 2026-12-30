"""
출력 예
판정별 경보 수: {'미확인': 1, '실제 위험': 15, '오탐': 6, '판단 보류': 2}
24시간 초과: 2건
  A-1110 46.4시간
  A-1117 26.9시간
미조치: 3건 ['A-1108', 'A-1115', 'A-1124']
구역별 실제 위험 수: {'A동 프레스': 4, 'B동 적재구역': 2, 'C동 지게차 통로': 6, 'D동 출하장': 3}
위험성평가 재검토 대상: ['A동 프레스', 'C동 지게차 통로', 'D동 출하장']
"""
import os
import pandas as pd
import plotly.express as px
import sys
sys.path.insert(0, "data")  # daily_report.py가 data 폴더에 있어서 경로를 알려 준다 (safety 폴더에서 실행)
import daily_report
from daily_report import add_section
daily_report.AUTHOR = "박태준"  # 원본 파일은 고치지 않고 작성자만 여기서 정한다

# 주어진 데이터
df = pd.read_csv("data/alerts_nov.csv", encoding="utf-8-sig", parse_dates=["발생시각", "조치완료시각"])

# ① 판정별 경보 수
print("판정별 경보 수:", df.groupby("판정").size().to_dict())

# ② 실제 위험만 골라 조치까지 걸린 시간 계산 (초 / 3600 = 시간, 조치완료시각이 빈 칸이면 결과도 빈 칸)
real = df[df["판정"] == "실제 위험"].copy()
real["걸린 시간"] = ((real["조치완료시각"] - real["발생시각"]).dt.total_seconds() / 3600).round(1)

# ③ 조치가 24시간을 넘긴 경보
late = real[real["걸린 시간"] > 24]
print(f"24시간 초과: {len(late)}건")
for alert_id, hours in zip(late["경보ID"], late["걸린 시간"]):
    print(f"  {alert_id} {hours}시간")

# ④ 조치 완료 시각이 빈 칸인 미조치 경보 (오탐·판단 보류는 빼고 실제 위험에서만 찾는다)
not_done = real[real["조치완료시각"].isna()]
print(f"미조치: {len(not_done)}건", list(not_done["경보ID"]))

# ⑤ 구역별 실제 위험 수, 3건 이상이면 위험성평가 재검토 대상
zone = real.groupby("구역").size()
review = zone[zone >= 3]
print("구역별 실제 위험 수:", zone.to_dict())
print("위험성평가 재검토 대상:", list(review.index))

# ⑥ 결과를 그려 저장하고, 문서 3절에 초안으로 넣는다
status = ["재검토 대상" if n >= 3 else "3건 미만" for n in zone]
fig = px.bar(x=list(zone.index), y=list(zone), color=status, text=list(zone),
             color_discrete_map={"재검토 대상": "#E03131", "3건 미만": "#ADB5BD"},
             category_orders={"x": list(zone.index)},
             title=f"11월 구역별 실제 위험 - 재검토 대상 {len(review)}곳 (24시간 초과 {len(late)}건, 미조치 {len(not_done)}건)")
fig.update_layout(xaxis_title="", yaxis_title="실제 위험 (건)", legend_title="", width=900, height=450)
os.makedirs("out", exist_ok=True)
fig.write_html("out/p3_open_alerts.html")

opinion = "미조치 3건(A-1108·A-1115·A-1124)을 가장 먼저 조치하고, 실제 위험이 3건 이상인 A동 프레스·C동 지게차 통로·D동 출하장은 위험성평가를 다시 해야 한다."  # 내 판단 한 문장
add_section(3, "초안", fig=fig, opinion=opinion)  # 3절이 이미 "확정"이면 초안으로 덮어쓰지 않는다
