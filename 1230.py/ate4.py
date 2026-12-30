# 종합 실습 ④. 영상 요청 검토와 제공 기록
# 목표: 영상 요청 8건을 검토 규칙 순서대로 판정하고, 허용·조건부 건은 제공 기록 대장으로 저장한다
import os
import sys
import pandas as pd
import plotly.graph_objects as go
sys.dont_write_bytecode = True  # data 폴더에 __pycache__를 새로 만들지 않는다
sys.path.insert(0, "data")  # daily_report.py가 data 폴더에 있어서 경로를 알려 준다 (safety 폴더에서 실행)
import daily_report
from daily_report import add_section
daily_report.AUTHOR = "박태준"  # 원본 파일은 고치지 않고 작성자만 여기서 정한다

# 주어진 데이터: 읽기만 하고 CSV에 다시 저장하지 않는다
reqs = pd.read_csv("data/video_requests.csv", encoding="utf-8-sig", parse_dates=["요청일"])
FOLDER = os.path.join("safety_note", "day22")


# ① 검토 규칙을 위에서부터 차례로 적용한다 (return을 만나면 함수가 끝나서 아래 규칙은 보지 않는다)
def decide(purpose, own, law, agree, masked):  # 목적, 본인 영상, 법적 근거, 동의, 비식별 → (판정, 조건)
    if "근태" in purpose or "징계" in purpose:  # 1) 근태·징계 목적은 다른 조건보다 먼저 거절
        return "거절", "설치 목적(안전) 밖 이용"
    if own == "Y":                              # 2) 본인 영상
        return "허용", "본인 열람, 다른 사람은 가림"
    if law == "Y":                              # 3) 법적 근거
        return "허용", "근거 문서 확인, 필요한 시간·카메라만"
    if agree == "Y" or masked == "Y":           # 4) 동의 또는 비식별
        return "조건부", "동의 범위 또는 가린 영상만"
    return "보류", "개인정보 보호책임자 검토"   # 5) 위 어디에도 해당하지 않으면


# ② ③ 요청마다 판정과 조건을 출력하고, 본인 열람은 처리 기한(요청일 + 10일)도 함께 출력한다
results, conditions = [], []  # 요청 순서대로 판정과 조건을 모을 목록
for req_id, day, who, purpose, own, law, agree, masked in zip(
        reqs["요청ID"], reqs["요청일"], reqs["요청자"], reqs["목적"],
        reqs["본인 영상"], reqs["법적 근거"], reqs["동의"], reqs["비식별"]):
    result, condition = decide(purpose, own, law, agree, masked)
    results.append(result)
    conditions.append(condition)
    line = f"{req_id} {who}: {result} - {condition}"
    if own == "Y":
        line += f" / 기한 {day + pd.Timedelta(days=10):%Y-%m-%d}"
    print(line)
reqs["판정"] = results  # 메모리에 있는 표에만 새 열을 붙인다 (원본 CSV는 그대로)
reqs["조건"] = conditions

# ④ 판정별 건수
print("판정별:", {name: results.count(name) for name in ["허용", "조건부", "거절", "보류"]})

# ⑤ 허용·조건부 건만 골라 제공 기록 대장으로 저장한다 (utf-8-sig: 엑셀에서 한글이 깨지지 않는다)
log = reqs[(reqs["판정"] == "허용") | (reqs["판정"] == "조건부")][["요청ID", "요청자", "목적", "조건"]]
log.to_csv(os.path.join(FOLDER, "video_log.csv"), index=False, encoding="utf-8-sig")
print("제공 기록 대장:", len(log), "건 저장")

# ⑥ 보류 건은 책임자 검토 목록으로 출력한다
print("개인정보 보호책임자 검토 필요:", list(reqs[reqs["판정"] == "보류"]["요청ID"]))

# ⑦ 결과를 그려 저장하고, 문서 4절에 확정으로 넣는다
color = {"허용": "#E7F5EC", "조건부": "#FFF4E5", "거절": "#FFD6D6", "보류": "#F1F3F5"}  # 초록, 주황, 빨강, 회색
cols = ["요청ID", "요청자", "목적", "판정", "조건"]
fig = go.Figure(
    go.Table(columnwidth=[70, 150, 170, 70, 250],
             header=dict(values=cols, fill_color="#33395C", font=dict(color="white")),
             cells=dict(values=[reqs[c] for c in cols], align="left", height=30,
                        fill_color=[[color[name] for name in results]] * len(cols))),  # 판정에 따라 행 색을 칠한다
    layout=dict(title="영상 요청 검토 결과 - 허용·조건부는 제공 기록 대장에 남긴다", width=1050, height=470))
fig.write_html(os.path.join(FOLDER, "c4_video_review.html"))  # 브라우저로 여는 파일

opinion = "근태 확인 목적인 V-03은 거절하고, 허용·조건부 6건은 조건을 지켜 제공한 뒤 대장에 남기며, 근거와 동의가 없는 V-07은 개인정보 보호책임자의 검토를 받기 전까지 영상을 주지 않아야 한다."  # 내 판단 한 문장
add_section(4, "확정", fig=fig, opinion=opinion)
