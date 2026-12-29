# 종합 실습 ⑤. 단계표와 역할표가 서로 맞는지 검사하고, 관제 노트로 저장한 뒤 관리자에게 보고한다
import os  # 저장 경로를 만들기 위해 불러온다
import pandas as pd  # 단계표와 역할표를 만들기 위해 불러온다
import plotly.graph_objects as go  # 표 그림(go.Table)을 그리기 위해 불러온다
from daily_report import add_section  # 운영안 문서 6절에 넣기 위해 불러온다

# 주어진 데이터
# ① 단계표와 역할표를 DataFrame으로 만든다 (두 표의 단계 순서는 같다)
stages = pd.DataFrame([
    {"단계": "카메라 입력", "담당자": "관제 엔지니어", "확인 항목": "야간 조명에서 사람 상자가 나오는가"},
    {"단계": "감지", "담당자": "관제 엔지니어", "확인 항목": "적재물 뒤 놓친 장면 수"},
    {"단계": "판정", "담당자": "안전관리자", "확인 항목": "지게차 3m·2초 조건이 통로 규칙과 같은가"},
    {"단계": "알림", "담당자": "관제 요원", "확인 항목": "경보 후 10초 안에 경광등이 켜졌나"},
    {"단계": "조치", "담당자": "관리감독자", "확인 항목": "알림이 잘 가는지"},
    {"단계": "보고", "담당자": "안전관리자", "확인 항목": "주간 경보 건수·조치 완료 비율"},
])
roles = pd.DataFrame([
    ["카메라 입력", "○", "●", "-", "-"],
    ["감지", "-", "●", "○", "-"],
    ["판정", "●", "○", "-", "○"],
    ["알림", "○", "○", "●", "○"],
    ["조치", "○", "-", "●", "○"],
    ["보고", "●", "○", "-", "○"],
], columns=["단계", "안전관리자", "관제 엔지니어", "관제 요원", "관리감독자"])
FOLDER = os.path.join("safety_note", "day21")


# ② 검사 1 : 역할표에서 주관(●)이 1명이 아닌 단계를 찾는다
def check_one_main():
    wrong = []
    for i in roles.index:
        count = 0  # 이 단계의 주관 수
        for role in roles.columns[1:]:  # 첫 열(단계)은 빼고 역할 열만 본다
            if roles.loc[i, role] == "●":
                count += 1
        if count != 1:
            wrong.append(roles.loc[i, "단계"])
    return wrong


# ③ 검사 2 : 단계표의 담당자가 역할표에서 주관(●)이 아닌 단계를 찾는다
def check_same_person():
    wrong = []
    for i in stages.index:
        person = stages.loc[i, "담당자"]
        if roles.loc[i, person] != "●":  # 담당자 이름이 곧 역할표의 열 이름이다
            wrong.append(stages.loc[i, "단계"])
    return wrong


# ④ 검사 3 : 확인 항목이 비었거나 "잘"이 들어간 단계를 찾는다
def check_clear_item():
    wrong = []
    for i in stages.index:
        item = stages.loc[i, "확인 항목"]
        if item == "" or "잘" in item:  # "잘"은 셀 수 없는 모호한 표현이다
            wrong.append(stages.loc[i, "단계"])
    return wrong


# ⑤ 검사마다 통과/확인 필요를 출력하고, 문제 단계 이름을 모은다
checks = [
    {"검사": "주관 1명", "문제": check_one_main()},
    {"검사": "담당자 = 주관", "문제": check_same_person()},
    {"검사": "확인 항목 구체적", "문제": check_clear_item()},
]
problems = []  # (검사 이름, 단계) 목록
bad_stages = []  # 문제가 있는 단계 (여러 검사에 걸려도 한 번만 센다)
for c in checks:
    if c["문제"]:
        print(f"{c['검사']}: 확인 필요 {c['문제']}")
    else:
        print(f"{c['검사']}: 통과")
    for stage in c["문제"]:
        problems.append((c["검사"], stage))
        if stage not in bad_stages:
            bad_stages.append(stage)

# ⑥ 두 표를 저장하고, 관리자 보고 두 줄을 출력한다
stages.to_csv(os.path.join(FOLDER, "stages.csv"), index=False, encoding="utf-8-sig")  # 엑셀에서 한글이 깨지지 않게 저장한다
roles.to_csv(os.path.join(FOLDER, "roles.csv"), index=False, encoding="utf-8-sig")
print("저장: stages.csv, roles.csv")

print("[관리자 보고]")
print(f"  {len(stages)}개 단계 중 {len(bad_stages)}개 단계에서 문제가 나왔다: {problems}")
print("  조치 단계는 담당자를 관리감독자로 확정하고, 확인 항목을 '조치 완료까지 걸린 시간'처럼 셀 수 있게 고친다.")

# ⑦ 두 표를 단계로 합쳐 표 그림으로 저장하고, 문서 6절에 확정으로 넣는다
note = stages.merge(roles, on="단계")
colors = []  # 행마다 칠할 색
for stage in note["단계"]:
    if stage in bad_stages:
        colors.append("#FFD6D6")  # 문제가 있는 단계는 빨간 행으로 표시한다
    else:
        colors.append("white")

fig = go.Figure(
    data=go.Table(
        header=dict(values=list(note.columns), fill_color="#33395C", font=dict(color="white", size=13), height=30),
        cells=dict(values=[note[name] for name in note.columns], fill_color=[colors], font=dict(size=13), height=36),
    ),
    layout=dict(title="관제 노트 - 단계표와 역할표 (빨간 행은 확인 필요)", width=1300, height=620),  # 문서에서 너비가 줄어도 행이 잘리지 않는 높이
)
fig.write_html(os.path.join(FOLDER, "c5_control_note.html"))

opinion = "조치 단계는 담당자를 관리감독자로 확정해 두 표를 맞추고, 확인 항목을 '조치 완료까지 걸린 시간'처럼 셀 수 있게 고친 뒤 운영을 시작해야 한다."  # 내 판단 한 문장
add_section(6, "확정", fig=fig, opinion=opinion)
