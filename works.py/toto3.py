# 종합 실습 ③. 위험구역 체류 기록에 체류 기준 6단계를 적용해 오탐·미탐을 기록하고, 미탐 없이 오탐이 가장 적은 기준을 찾는다
import os  # 저장 경로를 만들기 위해 불러온다
import pandas as pd  # 체류 기록을 읽고 계산하기 위해 불러온다
import plotly.express as px  # 선그래프를 그리기 위해 불러온다
from daily_report import add_section  # 운영안 문서 4절에 넣기 위해 불러온다

# 주어진 데이터
df = pd.read_csv("data/zone_stay.csv", encoding="utf-8-sig")  # 검토 결과 = 관리자가 영상을 보고 정한 정답
limits = [2, 4, 5, 6, 8, 10]
FOLDER = os.path.join("safety_note", "day21")

# ① 기록마다 체류 시간(초)을 계산한다
df["체류(초)"] = (pd.to_datetime(df["이탈시각"]) - pd.to_datetime(df["진입시각"])).dt.total_seconds()

# ② 기준마다 경보·정탐·오탐·미탐 수를 세고, ③ 미탐이 0이면 "사용 가능", 아니면 "제외"로 판정한다
danger = df["검토 결과"] == "위험"
normal = df["검토 결과"] == "정상"
rows = []
for limit in limits:
    alarm = df["체류(초)"] >= limit  # 기준 이상 머물면 경보가 울린다
    hit = (alarm & danger).sum()  # 정탐: 울렸고 실제로 위험
    false_alarm = (alarm & normal).sum()  # 오탐: 울렸지만 정상
    miss = (~alarm & danger).sum()  # 미탐: 안 울렸는데 위험
    result = "사용 가능" if miss == 0 else "제외"  # 미탐 1건은 오탐 여러 건보다 무겁다
    rows.append({"기준(초)": limit, "경보": alarm.sum(), "정탐": hit, "오탐": false_alarm, "미탐": miss, "판정": result})
    print(f"기준 {limit}초 경보 {alarm.sum()} 정탐 {hit} 오탐 {false_alarm} 미탐 {miss} {result}")
log = pd.DataFrame(rows)

# ④ 사용 가능한 기준 중 오탐이 가장 적은 값을 고른다
best = log[log["판정"] == "사용 가능"].sort_values("오탐").iloc[0]
print(f"선택: {best['기준(초)']}초 (오탐 {best['오탐']}건, 미탐 {best['미탐']}건)")

# ⑤ 실험표를 csv로 저장한다
os.makedirs(FOLDER, exist_ok=True)  # 저장 폴더가 없으면 만든다
log.to_csv(os.path.join(FOLDER, "stay_log.csv"), index=False, encoding="utf-8-sig")  # 엑셀에서 한글이 깨지지 않게 저장한다

# ⑥ 어느 기준에서도 남는 오탐(가장 긴 기준에서도 경보가 울리는 정상 기록)과 메모를 출력하고 보고한다
remain = df[(df["체류(초)"] >= max(limits)) & normal]
for _, row in remain.iterrows():
    print("남는 오탐:", row["기록ID"], row["체류(초)"], "초", row["메모"])
print("[관리자 보고] 허가된 점검처럼 오래 머무는 정상 작업은 시간 기준으로 거를 수 없어 작업 허가 목록과 함께 판정해야 한다.")

# ⑦ 결과를 선그래프로 저장하고, 문서 4절에 확정으로 넣는다
long = log.melt(id_vars="기준(초)", value_vars=["오탐", "미탐"], var_name="종류", value_name="건수")  # 종류별로 선을 나누기 위해 세로로 길게 바꾼다
fig = px.line(long, x="기준(초)", y="건수", color="종류", markers=True, title="체류 기준에 따른 오탐·미탐")
fig.update_layout(width=900, height=420)
fig.update_xaxes(dtick=2)  # 가로축 눈금을 2, 4, 6, 8, 10으로 표시한다
fig.update_yaxes(dtick=2)  # 세로축 눈금도 2건 간격으로 표시한다
fig.write_html(os.path.join(FOLDER, "c3_stay_experiment.html"))

opinion = f"체류 기준은 미탐이 없으면서 오탐이 {best['오탐']}건으로 가장 적은 {best['기준(초)']}초로 정하고, 허가된 점검은 작업 허가 목록과 함께 판정해야 한다."  # 내 판단 한 문장
add_section(4, "확정", table=log, fig=fig, opinion=opinion)
