# 실습 2. 조사한 사례를 추가하고, 숫자로 된 효과가 있는 사례만 골라 비교표로 저장한다
import os  # out 폴더를 만들기 위해 불러온다
import pandas as pd  # 사례 표를 읽고 고르기 위해 불러온다
import plotly.graph_objects as go  # 비교표를 그리기 위해 불러온다
from daily_report import add_section  # 운영안 문서 1절에 넣기 위해 불러온다

# ① 사례 표를 읽어 사례 수를 출력한다
df = pd.read_csv("data/cases.csv")  # safety 폴더에서 실행해야 경로가 맞는다
print(f"처음 사례 수: {len(df)}건")

# ② 조사한 사례 한 건을 맨 아래에 추가한다 (열 7개 순서 그대로)
df.loc[len(df)] = [
    "거제 조선소 AI CCTV",  # 사례
    "제조(조선)",  # 업종
    "떨어짐·끼임·부딪힘 등 사고 유형 6가지",  # 감지 대상
    "안전관리자",  # 경보 받는 사람
    "근로자 안전의식 30% 이상 향상(관계자 발언)",  # 효과
    "사고 건수가 얼마나 줄었는지는 공개되지 않음",  # 한계
    "세계일보 2023-10-17",  # 출처
]
print(f"추가 후 사례 수: {len(df)}건")

# ③ 효과 열에 숫자가 들어 있는 사례만 고른다
has_number = df["효과"].str.contains(r"\d")  # \d는 숫자 한 글자를 뜻한다
number_df = df[has_number]  # 조건이 True인 행만 남긴다
print(f"숫자가 있는 효과: {len(number_df)}건")
print(number_df[["사례", "효과"]].to_string(index=False))

# ④ 업종별 사례 수를 출력한다
print("업종별 사례 수:", df.groupby("업종").size().to_dict())

# ⑤ 추가한 사례까지 전체 표를 저장하고, 저장한 파일을 다시 읽어 사례 수를 확인한다
os.makedirs("out", exist_ok=True)  # 저장 폴더가 없으면 만든다
df.to_csv("out/my_cases.csv", index=False, encoding="utf-8-sig")  # 엑셀에서 한글이 깨지지 않게 저장한다
saved = pd.read_csv("out/my_cases.csv")
print(f"저장한 사례 수: {len(saved)}건")

# ⑥ 숫자가 있는 사례만 비교표로 그려 저장하고, 문서 1절에 확정으로 넣는다
table_df = number_df[["사례", "업종", "경보 받는 사람", "효과", "한계", "출처"]]  # 비교에 필요한 열만 쓴다
fig = go.Figure(go.Table(
    columnwidth=[1.3, 0.8, 1.2, 1.8, 1.7, 1.4],  # 글이 긴 열을 넓게 잡는다
    header=dict(values=list(table_df.columns), fill_color="#5D77FB", font=dict(color="white"), align="left"),
    cells=dict(values=[table_df[c] for c in table_df.columns], align="left", height=30),
))
fig.update_layout(title=f"효과를 숫자로 밝힌 도입 사례는 {len(df)}건 중 {len(number_df)}건이다", width=1100, height=420)
fig.write_html("out/p2_case_table.html")

opinion = "제지 공장이 화재 감지를 평균 5분에서 1~2초로 줄인 사례가 전후 비교가 가능해 예산 근거로 가장 알맞다."  # 내 판단 한 문장
add_section(1, "확정", table=table_df, opinion=opinion)  # 문서에서는 글자가 잘리지 않게 표로 넣는다
print(f"[내 판단] {opinion}")
