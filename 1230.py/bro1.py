"""
출력 예
A 물류센터: ['중처법', '위험성평가', '노사협의회 협의(감시 설비)'] / 위험성평가 과태료 2027-01-01부터
B 금속가공: ['중처법', '위험성평가', '노사협의회 협의(감시 설비)'] / 위험성평가 과태료 2028-01-01부터
C 오피스텔 신축: ['중처법', '위험성평가', '노사협의회 협의(감시 설비)'] / 위험성평가 과태료 2027-01-01부터
D 식품공장: ['중처법', '위험성평가', '노사협의회 협의(감시 설비)', '안전보건 공시'] / 위험성평가 과태료 2027-01-01부터
E 포장 작업장: ['위험성평가'] / 위험성평가 과태료 2028-01-01부터
2027-01-01부터 과태료 대상: 3 곳
"""
import os
import pandas as pd
import plotly.graph_objects as go
import sys
sys.path.insert(0, "data")  # daily_report.py가 data 폴더에 있어서 경로를 알려 준다 (safety 폴더에서 실행)
import daily_report
from daily_report import add_section
daily_report.AUTHOR = "박태준"  # 원본 파일은 고치지 않고 작성자만 여기서 정한다

# 주어진 데이터
sites = [                                              # 사업장 조건
    {"이름": "A 물류센터", "업종": "물류", "근로자": 120, "공사금액": 0},
    {"이름": "B 금속가공", "업종": "제조", "근로자": 42, "공사금액": 0},
    {"이름": "C 오피스텔 신축", "업종": "건설", "근로자": 35, "공사금액": 180},   # 공사금액(억 원)
    {"이름": "D 식품공장", "업종": "제조", "근로자": 610, "공사금액": 0},
    {"이름": "E 포장 작업장", "업종": "제조", "근로자": 4, "공사금액": 0},
]

rows = []      # 표에 넣을 판정 결과
first = []     # 과태료가 2027-01-01부터인 사업장
for s in sites:
    laws = []  # 이 사업장에 적용되는 제도

    # ① 5명 이상이면 중처법
    if s["근로자"] >= 5:
        laws.append("중처법")

    # ② 위험성평가는 모든 사업장, 과태료 시작일은 규모로 판정
    laws.append("위험성평가")
    is_first = s["근로자"] >= 50 or (s["업종"] == "건설" and s["공사금액"] >= 50)
    start = "2027-01-01" if is_first else "2028-01-01"

    # ③ 30명 이상이면 노사협의회 협의, 500명 이상이면 안전보건 공시
    if s["근로자"] >= 30:
        laws.append("노사협의회 협의(감시 설비)")
    if s["근로자"] >= 500:
        laws.append("안전보건 공시")

    # ④ 사업장 이름, 적용 목록, 과태료 시작일 출력
    print(f"{s['이름']}: {laws} / 위험성평가 과태료 {start}부터")

    if is_first:
        first.append(s["이름"])
    rows.append({"사업장": s["이름"], "업종": s["업종"], "상시 근로자": s["근로자"],
                 "적용 제도": ", ".join(laws), "과태료 시작일": start})

# ⑤ 과태료가 2027-01-01부터인 사업장 수
print("2027-01-01부터 과태료 대상:", len(first), "곳")

# ⑥ 결과를 그려 저장하고, 문서 1절에 초안으로 넣는다
df = pd.DataFrame(rows)
colors = ["#FFD6D6" if d == "2027-01-01" else "white" for d in df["과태료 시작일"]]  # 먼저 준비할 곳은 빨간색
fig = go.Figure(go.Table(
    columnwidth=[1.3, 0.6, 0.9, 3.4, 1.1],
    header=dict(values=list(df.columns), fill_color="#5D77FB", font=dict(color="white", size=13), align="left"),
    cells=dict(values=[df[c] for c in df.columns], fill_color=[colors] * len(df.columns), align="left", height=30)))
fig.update_layout(title=f"사업장별 적용 제도 - {len(first)}곳은 2027-01-01부터 과태료 (빨간 행)", width=1100, height=380)
os.makedirs("out", exist_ok=True)
fig.write_html("out/p1_apply_check.html")

opinion = "A·C·D는 2027-01-01부터 과태료가 시작되므로 먼저 준비하고, E는 4명이라 중처법은 제외되지만 위험성평가는 해야 한다."  # 내 판단 한 문장
add_section(1, "초안", fig=fig, opinion=opinion)
