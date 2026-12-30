# 종합 실습 ②. 사업장별 의무와 남은 날
# 목표: 사업장 5곳의 적용 제도를 판정하고, 위험성평가 과태료 시작일까지 남은 날을 계산해 준비 순서를 정한다
import os
import sys
import pandas as pd
import plotly.express as px
sys.dont_write_bytecode = True  # data 폴더에 __pycache__를 새로 만들지 않는다
sys.path.insert(0, "data")  # daily_report.py가 data 폴더에 있어서 경로를 알려 준다 (safety 폴더에서 실행)
import daily_report
from daily_report import add_section
daily_report.AUTHOR = "박태준"  # 원본 파일은 고치지 않고 작성자만 여기서 정한다

# 주어진 데이터: 읽기만 하고 CSV에 다시 저장하지 않는다
df = pd.read_csv("data/sites.csv", encoding="utf-8-sig")
TODAY = pd.Timestamp("2026-12-21")  # 기준일
FOLDER = os.path.join("safety_note", "day22")  # 결과를 저장할 폴더

# ① 공사금액 빈 칸은 0으로 바꾼다 (메모리에 있는 표만 바뀌고 원본 CSV는 그대로)
df["공사금액(억)"] = df["공사금액(억)"].fillna(0)

# ② ③ 사업장을 한 곳씩 보면서 적용 제도와 과태료 시작일을 판정한다
serious, council, notice, risk = [], [], [], []  # 중처법, 노사협의회 협의, 공시, 위험성평가
starts = []  # 위험성평가 과태료 시작일
counts = []  # 적용 제도 수
for kind, people, money in zip(df["업종"], df["상시 근로자"], df["공사금액(억)"]):
    # ② 근로자 수로 O / X를 정한다
    a = "O" if people >= 5 else "X"    # 중처법 적용: 5명 이상
    b = "O" if people >= 30 else "X"   # 노사협의회 협의: 30명 이상
    c = "O" if people >= 500 else "X"  # 공시: 500명 이상
    d = "O"                            # 위험성평가: 규모와 관계없이 모든 사업장
    serious.append(a)
    council.append(b)
    notice.append(c)
    risk.append(d)
    counts.append([a, b, c, d].count("O"))  # 적용 제도 수 = O의 개수
    # ③ 50명 이상 또는 건설 50억 원 이상이면 2027년, 나머지는 2028년부터
    if people >= 50 or (kind == "건설" and money >= 50):
        starts.append("2027-01-01")
    else:
        starts.append("2028-01-01")
df["중처법 적용"] = serious
df["노사협의회 협의"] = council
df["공시"] = notice
df["위험성평가"] = risk
df["제도 수"] = counts
df["과태료 시작일"] = pd.to_datetime(starts)  # 글자 리스트를 날짜 열로 바꾼다

# ④ 남은 날 = 과태료 시작일 - 기준일
df["남은 날"] = (df["과태료 시작일"] - TODAY).dt.days

# ⑤ 남은 날이 적은 순으로 정렬한다 (남은 날이 같으면 사업장 이름순)
df = df.sort_values(["남은 날", "사업장"])
print(df[["사업장", "상시 근로자", "남은 날", "제도 수"]].to_string(index=False))

# ⑥ 남은 날이 30일 안인 사업장 = 이번 달 준비
urgent = df[df["남은 날"] <= 30]
print("이번 달 준비:", list(urgent["사업장"]))

# ⑦ 결과를 그려 저장하고, 문서 1절에 확정으로 넣는다
fig = px.bar(df, x="사업장", y="남은 날", color="업종", text="남은 날",
             labels={"사업장": "", "남은 날": "남은 날 (일)"},  # 축 제목
             title=f"위험성평가 과태료까지 남은 날 - {len(urgent)}곳은 이번 달 준비",
             width=900, height=450)
fig.write_html(os.path.join(FOLDER, "c2_site_duty.html"))  # 브라우저로 여는 파일

opinion = "A 물류센터·C 오피스텔 신축·D 식품공장은 11일 뒤인 2027-01-01부터 위험성평가 과태료가 시작되므로 이번 달에 먼저 준비하고, B 금속가공과 E 포장 작업장은 2028-01-01 전까지 이어서 준비해야 한다."  # 내 판단 한 문장
add_section(1, "확정", fig=fig, opinion=opinion)