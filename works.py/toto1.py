# 종합 실습 ①. 알림 후 확인이 기준보다 늦은 경보를 찾고, 기준별·확인자별로 늦은 건수를 비교해 보고한다
import os  # out 폴더를 만들기 위해 불러온다
import pandas as pd  # 경보 기록을 읽고 시간을 계산하기 위해 불러온다
import plotly.express as px  # 막대그래프를 그리기 위해 불러온다
from daily_report import add_section  # 운영안 문서 5절에 넣기 위해 불러온다

# 주어진 데이터
df = pd.read_csv("data/alert_trace.csv", encoding="utf-8-sig")  # safety 폴더에서 실행해야 경로가 맞는다
LIMIT = 60                                             # 알림 후 60초 안에 확인
tests = [30, 60, 120]

# ① 경보마다 알림→확인 걸린 시간(초)을 계산한다
df["확인까지(초)"] = (pd.to_datetime(df["확인시각"]) - pd.to_datetime(df["알림시각"])).dt.total_seconds()

# ② 기준마다 늦은 경보 수를 출력한다
for t in tests:
    print(f"기준 {t}초 → 늦은 경보 {(df['확인까지(초)'] > t).sum()}건")

# ③ 기준 60초로 늦은 경보의 ID·구역·확인자·초를 출력한다
late = df[df["확인까지(초)"] > LIMIT]
for _, row in late.iterrows():
    print(row["경보ID"], row["구역"], row["확인자"], row["확인까지(초)"])

# ④ 확인자별 늦은 건수를 출력한다 (전체 df에서 이름을 뽑아야 0건인 확인자도 나온다)
counts = {}  # 확인자 : 늦은 건수
for name in sorted(df["확인자"].unique()):
    counts[name] = int((late["확인자"] == name).sum())
print("확인자별 늦은 건수:", counts)

# ⑤ 늦은 비율과 가장 많이 늦은 확인자로 관리자 보고를 출력한다
rate = len(late) / len(df) * 100
worst = max(counts, key=counts.get)  # 늦은 건수가 가장 많은 확인자
share = "모두" if counts[worst] == len(late) else f"{counts[worst]}건이"  # 한 사람에게 전부 몰렸는지에 따라 표현을 바꾼다
print(f"[관리자 보고] {len(df)}건 중 {len(late)}건({rate:.0f}%)이 {LIMIT}초를 넘겨 확인됐다. "
      f"늦은 건은 {share} {worst} 근무 시간이라 그 시간대의 알림 수신 방식을 점검한다.")

# ⑥ 결과를 막대그래프로 저장하고, 문서 5절에 확정으로 넣는다
df["판정"] = "기준 이내"
df.loc[df["확인까지(초)"] > LIMIT, "판정"] = "늦음"
fig = px.bar(df, x="경보ID", y="확인까지(초)", color="판정", text="확인까지(초)",
             color_discrete_map={"기준 이내": "#5D77FB", "늦음": "#C92A2A"},
             title=f"알림 후 확인까지 걸린 시간 (기준 {LIMIT}초)")
fig.add_hline(y=LIMIT, line_dash="dash", line_color="#33395C")  # 기준 시간을 점선으로 표시한다
fig.update_layout(width=900, height=420)
os.makedirs("out", exist_ok=True)  # 저장 폴더가 없으면 만든다
fig.write_html("out/c1_late_alerts.html")

opinion = f"늦은 확인 {len(late)}건은 개인의 탓으로 보기보다, {worst} 근무 시간대의 알림이 제때 전달되는지부터 점검해야 한다."  # 내 판단 한 문장
add_section(5, "확정", fig=fig, opinion=opinion)
