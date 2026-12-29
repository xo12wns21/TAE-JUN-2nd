# 실습 3. 역할표에서 주관(●)이 1명이 아닌 단계를 찾고, 문제 있는 행을 빨갛게 표시한다
import os  # out 폴더를 만들기 위해 불러온다
import pandas as pd  # 역할표를 읽고 고르기 위해 불러온다
import plotly.graph_objects as go  # 표를 그리기 위해 불러온다
from daily_report import add_section  # 운영안 문서 3절에 넣기 위해 불러온다

# ① 역할표를 읽고, 첫 열(단계)을 뺀 나머지 열 이름을 역할 목록으로 만든다
df = pd.read_csv("data/role_table.csv", encoding="utf-8-sig")  # safety 폴더에서 실행해야 경로가 맞는다
roles = list(df.columns[1:])

# ② 단계마다 ● 개수를 세어 "주관 수" 열로 추가한다
counts = []  # 단계별 주관 수
for i in range(len(df)):  # 행(단계)을 하나씩 본다
    count = 0
    for role in roles:  # 그 단계의 역할을 하나씩 본다
        if df.loc[i, role] == "●":
            count = count + 1
    counts.append(count)
df["주관 수"] = counts
print(df[["단계", "주관 수"]])

# ③ 주관 수가 1이 아닌 단계 이름을 리스트로 모아 출력한다
problem_df = df[df["주관 수"] != 1]  # 조건이 True인 행만 남긴다
problems = list(problem_df["단계"])
print("확인 필요:", problems)

# ④ 문제 단계마다 관리자 보고를 한 줄씩 출력한다
for step in problems:
    print(f"[관리자 보고] '{step}' 단계는 주관자가 1명이 아니므로 책임자를 다시 정해야 한다.")

# ⑤ 문제 있는 행을 빨갛게 칠한 표를 저장하고, 문서 3절에 초안으로 넣는다
row_colors = []  # 행마다 칠할 색
for count in df["주관 수"]:
    if count != 1:
        row_colors.append("#FFB3B3")  # 문제 있는 행은 빨간색
    else:
        row_colors.append("white")

fig = go.Figure(go.Table(
    header=dict(values=list(df.columns), fill_color="#5D77FB", font=dict(color="white"), align="center"),
    cells=dict(values=[df[c] for c in df.columns],
               fill_color=[row_colors] * len(df.columns),  # 모든 열에 같은 행 색을 넣어 한 줄 전체를 칠한다
               align="center", height=30),
))
fig.update_layout(title=f"주관이 1명이 아닌 단계는 {len(df)}단계 중 {len(problems)}단계이다", width=900, height=420)
os.makedirs("out", exist_ok=True)  # 저장 폴더가 없으면 만든다
fig.write_html("out/p3_role_check.html")

opinion = "알림은 관제 요원, 보고는 안전관리자를 주관 1명으로 정해야 서로 미루거나 빠뜨리는 일이 없다."  # 내 판단 한 문장
add_section(3, "초안", fig=fig, opinion=opinion)
