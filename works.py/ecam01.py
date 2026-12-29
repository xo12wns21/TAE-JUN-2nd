# 실습 1. 체류 시간 기준을 3초, 5초, 10초로 바꿔 경보 수를 비교하고, 놓친 미착용이 1건 이하인 기준을 고른다
import os  # out 폴더를 만들기 위해 불러온다
import plotly.express as px  # 막대그래프를 그리기 위해 불러온다
from daily_report import add_section  # 운영안 문서 4절에 넣기 위해 불러온다

stays = [  # 위험구역 체류 기록 (초)
    {"사람": "작업자1", "진입": 3, "이탈": 5, "안전모": True},
    {"사람": "작업자2", "진입": 8, "이탈": 20, "안전모": False},
    {"사람": "작업자3", "진입": 12, "이탈": 14, "안전모": False},
    {"사람": "작업자1", "진입": 30, "이탈": 41, "안전모": True},
    {"사람": "작업자4", "진입": 35, "이탈": 39, "안전모": False},
    {"사람": "작업자2", "진입": 50, "이탈": 58, "안전모": False},
]
limits = [3, 5, 10]  # 비교할 체류 시간 기준 (초)

# ① 기록마다 머문 시간(이탈 - 진입)을 계산해 출력한다
for s in stays:
    s["머문 시간"] = s["이탈"] - s["진입"]  # 뒤에서 다시 쓰려고 기록에 넣어 둔다
    print(f"{s['사람']}: {s['머문 시간']}초, 안전모 {s['안전모']}")

# ②③ 기준마다 경보 대상과 놓친 미착용 수를 구해 출력한다
alert_counts = []  # 기준별 경보 수
candidates = []  # 놓친 미착용이 1건 이하인 기준
for limit in limits:
    alerts = []  # 경보가 울린 사람 이름
    missed = 0  # 미착용인데 경보가 안 된 기록 수
    for s in stays:
        if s["머문 시간"] >= limit and not s["안전모"]:  # 기준 이상 머물고 미착용이면 경보
            alerts.append(s["사람"])
        elif not s["안전모"]:  # 미착용이지만 기준보다 짧게 머물렀으면 놓친 기록
            missed = missed + 1
    print(f"기준 {limit}초: 경보 {len(alerts)}건 {alerts}, 놓친 미착용 {missed}건")
    alert_counts.append(len(alerts))
    if missed <= 1:
        candidates.append(limit)

# ④ 놓친 수가 1 이하인 기준 중 가장 큰 값을 고른다
chosen = max(candidates)
print(f"선택: {chosen}초")

# ⑤ 선택한 기준과 그 이유를 관리자 보고 한 줄로 출력한다
opinion = f"체류 기준은 {chosen}초로 정한다. 놓친 미착용이 1건 이하인 기준 중 가장 길어 불필요한 경보를 줄일 수 있기 때문이다."
print(f"[관리자 보고] {opinion}")

# ⑥ 기준별 경보 수를 막대그래프로 저장하고, 문서 4절에 초안으로 넣는다
labels = [f"{limit}초" for limit in limits]  # 가로축에 쓸 이름
fig = px.bar(x=labels, y=alert_counts, text=alert_counts,
             title=f"놓친 미착용이 1건 이하인 체류 기준은 {chosen}초이다")
fig.update_layout(xaxis_title="체류 시간 기준", yaxis_title="경보 수 (건)", width=900, height=420)
fig.update_yaxes(dtick=1)  # 건수는 정수이므로 눈금을 1씩 표시한다
os.makedirs("out", exist_ok=True)  # 저장 폴더가 없으면 만든다
fig.write_html("out/p1_stay_limit.html")
add_section(4, "초안", fig=fig, opinion=opinion)
