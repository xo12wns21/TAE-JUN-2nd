# 실습 1. 체류 시간 기준을 바꿔 경보 수와 놓친 미착용을 비교한다
import os  # out 폴더를 만들기 위해 불러온다
import plotly.express as px  # 기준별 경보 수 막대 그래프를 그리기 위해 불러온다
from daily_report import add_section  # 운영안 문서 4절에 초안을 넣기 위해 불러온다

# 주어진 데이터
stays = [                                          # 위험구역 체류 기록 (초)
    {"사람": "작업자1", "진입": 3, "이탈": 5, "안전모": True},
    {"사람": "작업자2", "진입": 8, "이탈": 20, "안전모": False},
    {"사람": "작업자3", "진입": 12, "이탈": 14, "안전모": False},
    {"사람": "작업자1", "진입": 30, "이탈": 41, "안전모": True},
    {"사람": "작업자4", "진입": 35, "이탈": 39, "안전모": False},
    {"사람": "작업자2", "진입": 50, "이탈": 58, "안전모": False},
]
limits = [3, 5, 10]  # 비교할 체류 시간 기준(초)

# ① 기록마다 머문 시간(이탈 - 진입)을 계산해 출력한다
for s in stays:  # 체류 기록을 한 줄씩 확인한다
    stay = s["이탈"] - s["진입"]  # 머문 시간은 이탈 시각에서 진입 시각을 뺀 값이다
    print(f"{s['사람']} {stay}초 안전모 {s['안전모']}")  # 사람, 머문 시간, 안전모 여부를 출력한다

no_helmet = 0  # 미착용 기록 수를 세기 위한 시작값이다
for s in stays:  # 미착용 감지 수를 센다
    if not s["안전모"]:  # 안전모가 False인 기록만 미착용이다
        no_helmet = no_helmet + 1  # 미착용 기록 수를 1 늘린다

alert_counts = []  # 기준별 경보 수를 그래프에 쓰기 위해 모아 둔다
miss_ok = []  # 놓친 미착용이 1건 이하인 기준을 모아 둔다

# ②③ 기준마다 경보 대상과 놓친 미착용 수를 출력한다
for limit in limits:  # 3초, 5초, 10초 기준을 차례로 적용한다
    alerts = []  # 이번 기준에서 경보가 난 사람 이름을 담는다
    missed = 0  # 이번 기준에서 미착용인데 경보가 안 난 기록 수이다
    for s in stays:  # 같은 기록을 기준만 바꿔 다시 판정한다
        stay = s["이탈"] - s["진입"]  # 이번 기록의 머문 시간을 다시 계산한다
        if stay >= limit and not s["안전모"]:  # 기준 이상 머물고 안전모가 없으면 경보이다
            alerts.append(s["사람"])  # 경보 대상 이름을 목록에 넣는다
        elif not s["안전모"]:  # 미착용인데 위 경보 조건에 못 미치면 놓친 기록이다
            missed = missed + 1  # 놓친 미착용 수를 1 늘린다
    print(f"기준 {limit}초: 경보 {len(alerts)}건 {alerts} / 놓친 미착용 {missed}건")  # 경보와 놓친 수를 함께 출력한다
    alert_counts.append(len(alerts))  # 그래프에 쓸 경보 수를 저장한다
    if missed <= 1:  # 목표: 놓친 미착용이 1건 이하인 기준만 후보로 둔다
        miss_ok.append(limit)  # 조건을 만족한 기준을 후보 목록에 넣는다

# ④ 놓친 미착용이 1건 이하인 기준 중 가장 큰 값을 고른다
chosen = max(miss_ok)  # 후보 중 가장 큰 기준이 선택값이다
print(f"선택: {chosen}초")  # 선택한 기준을 출력한다

# ⑤ 선택한 기준과 이유를 관리자 보고 한 줄로 출력한다
reason = f"체류 {chosen}초 기준은 잠깐 지나간 1건만 빼고 미착용 체류를 모두 경보로 잡는다."  # 선택 이유를 한 문장으로 만든다
print(f"[관리자 보고] {reason}")  # 관리자 보고 형식으로 출력한다

# ⑥ 기준별 경보 수 막대 그래프를 그리고 문서 4절에 초안으로 넣는다
labels = []  # 가로축에 쓸 기준 이름을 담는다
for limit in limits:  # 3, 5, 10을 '3초'처럼 보이게 만든다
    labels.append(f"{limit}초")  # 기준 이름을 가로축 목록에 넣는다
fig = px.bar(x=labels, y=alert_counts, text=alert_counts, title=f"놓친 미착용이 1건 이하인 체류 기준은 {chosen}초이다")  # 선택 기준을 제목 한 문장에 넣는다
os.makedirs("out", exist_ok=True)  # 저장 폴더가 없으면 만든다
fig.write_html("out/p1_stay_limit.html")  # 그래프를 html 파일로 저장한다
add_section(4, "초안", fig=fig, opinion=reason)  # 문서 4절에 그래프와 판단 한 문장을 초안으로 넣는다
