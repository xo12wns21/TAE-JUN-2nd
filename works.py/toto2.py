# 종합 실습 ②. 역할표의 잘못된 칸을 규칙에 맞게 고쳐 다시 검사하고, 역할별 주관·협조 수를 세어 회의 참석 범위를 정한다
import os  # 저장 경로를 만들기 위해 불러온다
import pandas as pd  # 역할표를 읽고 고치기 위해 불러온다
import plotly.express as px  # 막대그래프를 그리기 위해 불러온다
from daily_report import add_section  # 운영안 문서 3절에 넣기 위해 불러온다

# 주어진 데이터
df = pd.read_csv("data/role_table.csv", encoding="utf-8-sig")  # safety 폴더에서 실행해야 경로가 맞는다
roles = list(df.columns[1:])
FOLDER = os.path.join("safety_note", "day21")


# ① 단계마다 ● 개수를 세어 1이 아닌 단계 리스트를 돌려준다
def check(df):
    wrong = []
    for _, row in df.iterrows():
        count = 0
        for role in roles:
            if row[role] == "●":
                count += 1
        if count != 1:  # 주관은 단계마다 꼭 한 명이어야 한다
            wrong.append(row["단계"])
    return wrong


# ② 고치기 전 검사 결과를 출력한다
print("고치기 전:", check(df) or "문제 없음")

# ③ 규칙대로 고친다 (원본 csv는 그대로 두고 읽어 온 df만 바꾼다)
i = df[df["단계"] == "알림"].index[0]
df.loc[i, "관제 엔지니어"] = "○"  # 알림 주관은 관제 요원만 맡는다
i = df[df["단계"] == "보고"].index[0]
df.loc[i, "안전관리자"] = "●"  # 보고 주관은 안전관리자가 맡는다

# ④ 고친 뒤 다시 검사한다 (빈 리스트면 문제 없음)
print("고친 뒤:", check(df) or "문제 없음")

# ⑤ 역할별 주관·협조 수를 세고, 협조가 가장 많은 역할을 관리자 보고로 출력한다
main = {}  # 역할 : 주관 수
help_count = {}  # 역할 : 협조 수
for role in roles:
    main[role] = 0
    help_count[role] = 0
    for mark in df[role]:
        if mark == "●":
            main[role] += 1
        elif mark == "○":
            help_count[role] += 1
    print(f"{role}: 주관 {main[role]} 협조 {help_count[role]}")

most = max(help_count.values())
top = [role for role in roles if help_count[role] == most]  # 같은 수면 모두 넣는다
print(f"[관리자 보고] 협조가 가장 많은 역할은 {top}({most}개 단계)라 주간 관제 회의에 항상 참석한다.")

# ⑥ 고친 역할표를 새 파일로 저장한다
os.makedirs(FOLDER, exist_ok=True)  # 저장 폴더가 없으면 만든다
df.to_csv(os.path.join(FOLDER, "role_table_fixed.csv"), index=False, encoding="utf-8-sig")  # 엑셀에서 한글이 깨지지 않게 저장한다

# ⑦ 결과를 묶은 막대그래프로 저장하고, 문서 3절에 확정으로 넣는다
rows = []
for role in roles:
    rows.append({"역할": role, "표시": "주관 ●", "개수": main[role]})
    rows.append({"역할": role, "표시": "협조 ○", "개수": help_count[role]})
fig = px.bar(pd.DataFrame(rows), x="역할", y="개수", color="표시", barmode="group", text="개수",
             color_discrete_map={"주관 ●": "#5D77FB", "협조 ○": "#B8C4FF"},
             title="고친 역할표의 역할별 업무량")
fig.update_layout(width=900, height=420)
fig.write_html(os.path.join(FOLDER, "c2_role_fix.html"))

opinion = f"단계마다 주관을 한 명으로 정해 경보가 멈추지 않게 하고, 협조가 가장 많은 {', '.join(top)}는 주간 관제 회의에 항상 참석해야 한다."  # 내 판단 한 문장
add_section(3, "확정", table=df, fig=fig, opinion=opinion)
