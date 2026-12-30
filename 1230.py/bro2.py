"""
출력 예
근거 없는 기능: ['얼굴로 작업자 신원 확인']
사람이 할 일이 빈 기능: ['얼굴로 작업자 신원 확인', '경보 처리 기록 보관']
대응 기능이 없는 의무: ['산안법 제51조']
        관제 기능       판정
   위험구역 침범 경보       정상
   보호구 미착용 경보       정상
얼굴로 작업자 신원 확인    도입 보류
  경보 다발 구역 통계       정상
  경보 처리 기록 보관 담당 지정 필요
[관리자 보고] 대응표 문제 4건 - 근거 없는 기능은 보류, ['산안법 제51조']에 대응할 연락 기능 추가 필요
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
df = pd.DataFrame([
    ["위험구역 침범 경보", "안전보건규칙 제20조", "출입 통제·조치"],
    ["보호구 미착용 경보", "안전보건규칙 제32조", "보호구 지급·착용 지도"],
    ["얼굴로 작업자 신원 확인", "", ""],
    ["경보 다발 구역 통계", "산안법 제36조", "평가·감소 대책 수립"],
    ["경보 처리 기록 보관", "중처법 시행령 제4조", ""],
], columns=["관제 기능", "근거", "사람이 할 일"])
duties = ["안전보건규칙 제20조", "안전보건규칙 제32조", "산안법 제36조", "산안법 제51조", "중처법 시행령 제4조"]

# ① 근거가 빈 칸인 기능
no_basis = df[df["근거"] == ""]
print("근거 없는 기능:", list(no_basis["관제 기능"]))

#칟 ② 사람이 할 일이 빈 칸인 기능
no_person = df[df["사람이 할 일"] == ""]
print("사람이 할 일이 빈 기능:", list(no_person["관제 기능"]))

# ③ duties 중 대응표의 근거 열에 없는 조항
missing = [d for d in duties if d not in list(df["근거"])]
print("대응 기능이 없는 의무:", missing)

# ④ 판정 열 만들기 (둘 다 빈 기능은 "도입 보류"가 우선이라 나중에 넣는다)
df["판정"] = "정상"
df.loc[df["사람이 할 일"] == "", "판정"] = "담당 지정 필요"
df.loc[df["근거"] == "", "판정"] = "도입 보류"
print(df[["관제 기능", "판정"]].to_string(index=False))

# ⑤ 문제 수 합계를 관리자 보고 한 줄로 출력
total = len(no_basis) + len(no_person) + len(missing)
print(f"[관리자 보고] 대응표 문제 {total}건 - 근거 없는 기능은 보류, {missing}에 대응할 연락 기능 추가 필요")

# ⑥ 결과를 그려 저장하고, 문서 2절에 초안으로 넣는다
colors = ["white" if v == "정상" else "#FFD6D6" for v in df["판정"]]  # 고칠 곳은 빨간색
fig = go.Figure(go.Table(
    header=dict(values=list(df.columns), fill_color="#5D77FB", font=dict(color="white", size=13), align="left"),
    cells=dict(values=[df[c] for c in df.columns], fill_color=[colors] * len(df.columns), align="left", height=30)))
fig.update_layout(title=f"대응표 빈칸 점검 - 문제 {total}건 (빨간 행은 고칠 곳), 대응 기능 없는 의무: {', '.join(missing)}", width=1000, height=380)
os.makedirs("out", exist_ok=True)
fig.write_html("out/p2_map_gap.html")

opinion = "얼굴 인식은 법령 근거가 없어 도입을 보류하고, 경보 처리 기록 보관은 담당자를 정하며, 산안법 제51조에 대응할 연락 기능을 추가해야 한다."  # 내 판단 한 문장
add_section(2, "초안", fig=fig, opinion=opinion)  # 2절이 이미 "확정"이면 초안으로 덮어쓰지 않는다
