# 종합 실습 ⑤. 영상 보관 기간 정하기
# 목표: 사건 8건의 접수·요청 지연으로 보관 기간별 남는 증거 수와 저장 용량을 비교해 보관 기간과 보존 절차를 정한다
import sys
import pandas as pd
import plotly.express as px
sys.dont_write_bytecode = True  # data 폴더에 __pycache__를 새로 만들지 않는다
sys.path.insert(0, "data")  # daily_report.py가 data 폴더에 있어서 경로를 알려 준다 (safety 폴더에서 실행)
import daily_report
from daily_report import add_section
daily_report.AUTHOR = "박태준"  # 원본 파일은 고치지 않고 작성자만 여기서 정한다

# 주어진 데이터: 읽기만 하고 CSV에 다시 저장하지 않는다
df = pd.read_csv("data/incidents.csv", encoding="utf-8-sig", parse_dates=["발생일", "접수일", "영상 요청일"])  # 사건 8건
periods, DAY_GB = [7, 14, 30, 60], 136  # 보관 기간 후보(일), 하루 용량(GB)

# ① 사건마다 접수 지연과 요청 지연을 일 단위로 계산한다 (메모리에 있는 표에만 새 열을 붙인다)
df["접수 지연"] = (df["접수일"] - df["발생일"]).dt.days
df["요청 지연"] = (df["영상 요청일"] - df["발생일"]).dt.days
print(df[["사건", "접수 지연", "요청 지연"]].to_string(index=False))

# ② ③ ④ 기간마다 같은 사건 8건을 다시 센다 (반복문 한 번에 실험표 한 줄)
rows = []
for days in periods:
    rows.append({"기간(일)": days,
                 "보존 절차 없음": (df["요청 지연"] <= days).sum(),  # ② 요청이 올 때까지 영상이 남아 있는 사건
                 "접수 즉시 보존": (df["접수 지연"] <= days).sum(),  # ③ 접수할 때 영상이 남아 있어 보존 표시한 사건
                 "용량(GB)": days * DAY_GB})                        # ④ 저장 용량
plan = pd.DataFrame(rows)

# ⑤ 실험표를 출력하고 저장한다 (utf-8-sig: 엑셀에서 한글이 깨지지 않는다)
print(plan.to_string(index=False))
plan.to_csv("safety_note/day22/retention_plan.csv", index=False, encoding="utf-8-sig")

# ⑥ 사건이 모두 남는 가장 짧은 기간: 기간이 짧은 순서이므로 조건에 맞는 행의 첫 줄이다
total = len(df)
fast = plan[plan["접수 즉시 보존"] == total].iloc[0]
slow = plan[plan["보존 절차 없음"] == total].iloc[0]
print("접수 즉시 보존:", fast["기간(일)"], "일 / 보존 절차 없음:", slow["기간(일)"], "일")

# ⑦ 관리자 보고 두 줄
print("[관리자 보고]")
print(f"  보존 절차 없이 사건 영상을 모두 남기려면 {slow['기간(일)']}일({slow['용량(GB)']}GB)이 필요하다.")
print(f"  사고·민원 접수 즉시 보존 표시를 하면 {fast['기간(일)']}일 보관으로도 {total}건이 모두 남는다.")

# ⑧ 결과를 그려 저장하고, 문서 5절에 확정으로 넣는다
long = plan.melt(id_vars="기간(일)", value_vars=["보존 절차 없음", "접수 즉시 보존"],
                 var_name="방식", value_name="남는 사건")  # 방식별로 선을 나누려고 세로로 긴 표로 바꾼다
fig = px.line(long, x="기간(일)", y="남는 사건", color="방식", markers=True, width=850, height=450,
              labels={"남는 사건": f"남는 사건 (건, {total}건 중)"},
              title=f"보관 기간별 남는 사건 영상 - 접수 즉시 보존이면 {fast['기간(일)']}일로 충분")
fig.write_html("safety_note/day22/c5_retention_plan.html")  # 브라우저로 여는 파일

opinion = "영상을 60일까지 오래 두기보다 보관 기간을 14일로 정하고, 사고·민원을 접수하는 즉시 해당 영상에 보존 표시를 하는 절차를 함께 운영해야 한다."  # 내 판단 한 문장
add_section(5, "확정", fig=fig, opinion=opinion)
