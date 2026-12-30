# 종합 실습 ①. 법령 근거와 관제 기능 대응표
# 목표: 관제 기능마다 근거 조항, 의무 주체, 관제가 돕는 것, 사람이 할 일을 한 줄로 정리하고 빈 곳을 검사한다
import os
import sys
import pandas as pd
import plotly.graph_objects as go
sys.dont_write_bytecode = True  # data 폴더에 __pycache__를 새로 만들지 않는다
sys.path.insert(0, "data")  # daily_report.py가 data 폴더에 있어서 경로를 알려 준다 (safety 폴더에서 실행)
import daily_report
from daily_report import add_section
daily_report.AUTHOR = "박태준"  # 원본 파일은 고치지 않고 작성자만 여기서 정한다

FOLDER = os.path.join("safety_note", "day22")  # 결과를 저장할 폴더

# 기능표: 관제 기능 8개 (재해 영상 보존은 사람이 할 일이 아직 비어 있다)
funcs = pd.DataFrame([
    ["위험구역 침범 경보", "안전보건규칙 제20조", "출입 금지 구역 진입을 알린다", "출입 통제·조치"],
    ["보호구 미착용 경보", "안전보건규칙 제32조", "미착용 장면과 시각을 남긴다", "보호구 지급·착용 지도"],
    ["난간 밖 신체 감지", "안전보건규칙 제42조", "난간 너머로 나간 순간을 알린다", "난간 보수·작업 중지"],
    ["급박한 위험 연락", "산안법 제51조", "관리감독자에게 바로 연락한다", "작업중지·대피 결정"],
    ["경보 다발 구역 통계", "산안법 제36조", "위험성평가 근거를 만든다", "평가·감소 대책 수립"],
    ["반기 경보·조치 보고", "중처법 시행령 제4조", "반기 현황을 정리한다", "점검·개선 지시"],
    ["재해 영상 보존", "산안법 제57조", "사고 전후 영상을 보존 표시한다", ""],
    ["영상 열람 요청 처리", "개인정보보호법 제35조", "요청과 처리일을 기록한다", "10일 안에 열람·가림 처리"],
], columns=["관제 기능", "조항", "관제가 돕는 것", "사람이 할 일"])

# ① 조항표를 읽어 조항 수를 출력한다 (읽기만 하고 원본은 고치지 않는다)
articles = pd.read_csv("data/law_articles.csv", encoding="utf-8-sig")
print("조항표:", len(articles), "개 조항")

# ② "조항" 열 기준으로 붙여 법령·제목·의무 주체를 채운다 (how="left": 기능 8개를 모두 남긴다)
df = funcs.merge(articles[["조항", "법령", "제목", "의무 주체"]], on="조항", how="left")
print(df[["관제 기능", "조항", "제목", "의무 주체"]].to_string(index=False))

# ③ 조항표에 없는 조항을 근거로 쓴 기능 = 제목이 빈 칸(NaN)인 줄
no_law = df[df["제목"].isna()]
print("조항표에 없는 근거:", list(zip(no_law["관제 기능"], no_law["조항"])))

# ④ 사람이 할 일이 빈 칸인 기능
no_work = df[df["사람이 할 일"] == ""]
print("사람이 할 일이 빈 기능:", list(no_work["관제 기능"]))

# ⑤ 의무 주체별 기능 수 (의무 주체가 NaN인 기능은 세지 않는다)
print("의무 주체별:", df.groupby("의무 주체").size().to_dict())

# ⑥ 대응표를 CSV로 저장한다 (utf-8-sig: 엑셀에서 한글이 깨지지 않는다)
df.to_csv(os.path.join(FOLDER, "law_map.csv"), index=False, encoding="utf-8-sig")

# ⑦ 관리자 보고 두 줄 (완성 = 제목도 있고 사람이 할 일도 있는 기능)
done = df[(df["제목"].isna() == False) & (df["사람이 할 일"] != "")]
print("[관리자 보고]")
print(f"  관제 기능 {len(df)}개 중 {len(done)}개는 근거와 담당이 모두 정리됐다.")
print(f"  {list(no_law['조항'])}은 원문을 확인해 조항표에 추가하고, {list(no_work['관제 기능'])}은 담당자를 정한다.")

# ⑧ 대응표를 그려 저장하고, 문서 2절에 확정으로 넣는다
cols = ["관제 기능", "조항", "의무 주체", "관제가 돕는 것", "사람이 할 일"]
values = [list(df[c]) for c in cols]  # 표는 열 단위로 값을 넣는다
values[2] = ["(조항표에 없음)" if empty else who for who, empty in zip(df["의무 주체"], df["의무 주체"].isna())]
colors = ["white" if name in list(done["관제 기능"]) else "#FFD6D6" for name in df["관제 기능"]]  # 고칠 곳은 빨간 행
fig = go.Figure(
    go.Table(columnwidth=[1.4, 1.5, 0.9, 2.2, 1.7],
             header=dict(values=cols, fill_color="#33395C", font=dict(color="white")),
             cells=dict(values=values, align="left", height=30, fill_color=[colors] * len(cols))),
    layout=dict(title="법령 근거와 관제 기능 대응표 (빨간 행은 고칠 곳)", width=1150, height=450))
fig.write_html(os.path.join(FOLDER, "c1_law_map.html"))  # 브라우저로 여는 파일

opinion = "난간 밖 신체 감지는 근거 조항을 원문에서 확인하고, 재해 영상 보존은 담당자를 정한 뒤 운영해야 한다."  # 내 판단 한 문장
add_section(2, "확정", fig=fig, opinion=opinion)
