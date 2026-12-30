# 종합 실습 ①. 관제 기능마다 근거 조항과 의무 주체, 사람이 할 일을 정리한 대응표를 만들고 빈 곳을 찾는다
import os  # 폴더를 만들고 경로를 합치기 위해 불러온다
import sys  # data 폴더의 파이썬 파일을 불러오기 위해 쓴다
import pandas as pd  # 표를 읽고 붙이기 위해 불러온다
import plotly.graph_objects as go  # 대응표를 그리기 위해 불러온다

sys.dont_write_bytecode = True  # data 폴더에 __pycache__가 생기지 않게 한다
sys.path.insert(0, "data")  # data/daily_report.py를 찾을 수 있게 한다 (safety 폴더에서 실행)
import daily_report  # 수업에서 준 day22 문서 도구를 불러온다
daily_report.AUTHOR = "박태준"  # 원본 파일은 그대로 두고 작성자 이름만 여기서 정한다

FOLDER = os.path.join("safety_note", "day22")  # 오늘 산출물을 저장할 폴더
os.makedirs(FOLDER, exist_ok=True)  # 저장 폴더가 없으면 만든다

# 관제 기능 8개 (재해 영상 보존은 사람이 할 일이 비어 있다)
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

# ① 조항표를 읽어 조항 수를 출력한다
articles = pd.read_csv("data/law_articles.csv", encoding="utf-8-sig")  # 읽기만 하고 고치지 않는다
print("조항표:", len(articles), "개 조항")

# ② "조항" 열을 기준으로 붙여 법령·제목·의무 주체를 채운다
df = funcs.merge(articles[["조항", "법령", "제목", "의무 주체"]], on="조항", how="left")  # 기능 8줄을 모두 남긴다
print(df[["관제 기능", "조항", "제목", "의무 주체"]].to_string(index=False))

# ③ 조항표에 없는 조항을 근거로 쓴 기능을 찾는다
no_article = df[df["제목"].isna()]  # 짝이 없으면 제목이 빈 칸(NaN)이다
print("조항표에 없는 근거:", list(zip(no_article["관제 기능"], no_article["조항"])))

# ④ 사람이 할 일이 빈 칸인 기능을 찾는다
no_person = df[df["사람이 할 일"] == ""]
print("사람이 할 일이 빈 기능:", list(no_person["관제 기능"]))

# ⑤ 의무 주체별 기능 수를 출력한다 (의무 주체가 NaN인 기능은 세지 않는다)
print("의무 주체별:", df.groupby("의무 주체").size().to_dict())

# ⑥ 대응표를 저장한다
df.to_csv(os.path.join(FOLDER, "law_map.csv"), index=False, encoding="utf-8-sig")  # 엑셀에서 한글이 깨지지 않게 한다

# ⑦ 관리자 보고 두 줄을 출력한다
is_done = df["제목"].notna() & (df["사람이 할 일"] != "")  # 제목도 있고 사람이 할 일도 있으면 완성이다
print("[관리자 보고]")
print(f"  관제 기능 {len(df)}개 중 {is_done.sum()}개는 근거와 담당이 모두 정리됐다.")
print(f"  {list(no_article['조항'])}은 원문을 확인해 조항표에 추가하고, {list(no_person['관제 기능'])}은 담당자를 정한다.")

# ⑧ 결과를 그려 저장하고, 문서 2절에 확정으로 넣는다
show = df[["관제 기능", "조항", "의무 주체", "관제가 돕는 것", "사람이 할 일"]].fillna("(조항표에 없음)")  # 그림에 쓸 열만 고른다
row_colors = ["white" if done else "#FFD6D6" for done in is_done]  # 고칠 곳은 빨간색으로 칠한다
fig = go.Figure(go.Table(
    columnwidth=[1.4, 1.5, 0.9, 2.2, 1.7],  # 글이 긴 열을 넓게 잡는다
    header=dict(values=list(show.columns), fill_color="#33395C", font=dict(color="white", size=13)),
    cells=dict(values=[show[c] for c in show.columns],
               fill_color=[row_colors] * len(show.columns),  # 모든 열에 같은 색을 넣어 한 줄 전체를 칠한다
               align="left", height=30),
))
fig.update_layout(title="법령 근거와 관제 기능 대응표 (빨간 행은 고칠 곳)", width=1100, height=460)
fig.write_html(os.path.join(FOLDER, "c1_law_map.html"))  # 브라우저로 여는 파일

opinion = "난간 밖 신체 감지는 근거 조항을 원문에서 확인하고, 재해 영상 보존은 담당자를 정한 뒤 운영해야 한다."  # 내 판단 한 문장
daily_report.add_section(2, "확정", fig=fig, opinion=opinion)
