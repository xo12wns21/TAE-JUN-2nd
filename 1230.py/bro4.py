"""
실습 4. 영상 열람 요청 처리 기한 점검
목표: 영상 열람 요청을 10일 안에 처리했는지 확인하고, 기한이 지난 미처리 요청을 찾는다

출력 예
R-01 / 기한 2026-11-30 / 기한 내 처리
R-02 / 기한 2026-12-04 / 기한 넘겨 처리
R-03 / 기한 2026-12-11 / 기한 내 처리
R-04 / 기한 2026-12-15 / 미처리·기한 지남
R-05 / 기한 2026-12-25 / 미처리·기한 남음
R-06 / 기한 2026-12-28 / 기한 내 처리
기한 내 처리 3건, 기한 넘겨 처리 1건(R-02), 미처리·기한 지남 1건(R-04), 미처리·기한 남음 1건(R-05)
오늘 처리할 목록: ['R-04']
"""
import sys
import pandas as pd
import plotly.express as px
sys.dont_write_bytecode = True  # data 폴더에 __pycache__를 새로 만들지 않는다
sys.path.insert(0, "data")  # daily_report.py가 data 폴더에 있어서 경로를 알려 준다 (safety 폴더에서 실행)
import daily_report
from daily_report import add_section
daily_report.AUTHOR = "박태준"  # 원본 파일은 고치지 않고 작성자만 여기서 정한다

# 주어진 데이터: 읽기만 하고 CSV에 다시 저장하지 않는다
# parse_dates: 글자로 된 날짜를 계산·비교할 수 있는 날짜로 바꾼다 (빈 처리일은 NaT가 된다)
df = pd.read_csv("data/view_requests.csv", encoding="utf-8-sig", parse_dates=["요청일", "처리일"])
TODAY = pd.Timestamp("2026-12-21")  # 기준일 (class.py의 수업 기준일과 같다. 날짜를 바꾸면 미처리 판정도 바뀐다)

# ① 처리 기한 = 요청일 + 10일 (열 전체에 한 번에 더해진다)
df["기한"] = df["요청일"] + pd.Timedelta(days=10)

# ② ③ 요청을 한 건씩 보면서 상태를 정한다
status = []  # 요청 순서대로 상태를 모을 목록
for done, empty, due in zip(df["처리일"], df["처리일"].isna(), df["기한"]):  # empty: 처리일이 비었으면 True
    # ② 처리일이 있으면 처리일과 기한을 비교한다 (기한 당일 처리도 기한 내로 본다)
    if not empty and done <= due:
        status.append("기한 내 처리")
    elif not empty and done > due:
        status.append("기한 넘겨 처리")
    # ③ 처리일이 비었으면 기준일과 기한을 비교한다 (기한 당일까지는 기한 남음으로 본다)
    elif empty and TODAY <= due:
        status.append("미처리·기한 남음")
    elif empty and TODAY > due:
        status.append("미처리·기한 지남")
df["상태"] = status  # 메모리에 있는 표에만 새 열을 붙인다 (원본 CSV는 그대로)

# ④ 요청ID, 기한, 상태를 출력하고 상태별 건수를 센다
for req_id, due, state in zip(df["요청ID"], df["기한"], df["상태"]):
    print(f"{req_id} / 기한 {due:%Y-%m-%d} / {state}")
counts = df["상태"].value_counts()  # 같은 상태끼리 몇 건인지 센다
summary = []  # "상태 n건(요청ID)" 글을 모을 목록
for state, n in counts.items():
    ids = ", ".join(df[df["상태"] == state]["요청ID"])  # 이 상태인 요청ID를 쉼표로 잇는다
    if state == "기한 내 처리":  # 문제없는 요청은 건수만 적는다
        summary.append(f"{state} {n}건")
    elif state != "기한 내 처리":  # 확인이 필요한 요청은 요청ID도 적는다
        summary.append(f"{state} {n}건({ids})")
print(", ".join(summary))

# ⑤ 기한이 지났는데 아직 처리하지 않은 요청 = 오늘 처리할 목록
urgent = df[df["상태"] == "미처리·기한 지남"]
print("오늘 처리할 목록:", list(urgent["요청ID"]))

# ⑥ 상태별 건수를 막대로 그려 저장하고, 문서 4절에 초안으로 넣는다
fig = px.bar(x=list(counts.index), y=list(counts), color=list(counts.index), text=list(counts),
             color_discrete_map={"기한 내 처리": "#2B7A3D", "기한 넘겨 처리": "#E08600",
                                 "미처리·기한 남음": "#ADB5BD", "미처리·기한 지남": "#E03131"},  # 급한 것은 빨간색
             labels={"x": "", "y": "요청 (건)", "color": "상태"},
             title=f"영상 열람 요청 처리 기한 점검 - 오늘 처리할 요청 {len(urgent)}건 ({', '.join(urgent['요청ID'])})",
             width=900, height=350)
fig.write_html("out/p4_view_deadline.html")  # 브라우저로 여는 파일

opinion = "기한(12월 15일)이 지난 R-04를 오늘 가장 먼저 처리하고, R-05는 12월 25일까지 처리하며, 기한을 넘겨 처리한 R-02는 늦은 이유를 확인해 다시 늦지 않게 해야 한다."  # 내 판단 한 문장
add_section(4, "초안", fig=fig, opinion=opinion)  # 4절이 이미 "확정"이면 초안으로 덮어쓰지 않는다
