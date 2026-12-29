# 실습 4. 경보 12건의 구간별 걸린 시간을 계산해, 시스템 구간과 사람 구간 중 어디가 오래 걸리는지 찾는다
import os  # out 폴더를 만들기 위해 불러온다
import pandas as pd  # 경보 기록을 읽고 시간을 계산하기 위해 불러온다
import plotly.express as px  # 막대그래프를 그리기 위해 불러온다
from daily_report import add_section  # 운영안 문서 5절에 넣기 위해 불러온다

df = pd.read_csv("data/alert_trace.csv", encoding="utf-8-sig")
time_cols = ["감지시각", "판정시각", "알림시각", "확인시각", "조치완료시각"]
segments = {"감지→알림": ("감지시각", "알림시각"), "알림→확인": ("알림시각", "확인시각"),
            "확인→조치": ("확인시각", "조치완료시각")}

# ① 시각 열 다섯 개를 날짜·시각으로 변환한다
for col in time_cols:
    df[col] = pd.to_datetime(df[col])  # 글자를 날짜·시각으로 바꿔야 뺄셈을 할 수 있다

# ② 경보마다 구간별 걸린 시간(초) 열 세 개를 만든다
for name, (start, end) in segments.items():
    df[name] = (df[end] - df[start]).dt.total_seconds()

# ③ 구간별 평균과 최대를 출력한다
means = {}  # 구간 이름 : 평균 (초)
for name in segments:
    means[name] = round(df[name].mean(), 1)
    print(f"{name} 평균 {means[name]}초 / 최대 {df[name].max()}초")

# ④ 평균이 가장 긴 구간을 찾아 관리자 보고 한 줄로 출력한다
owners = {"감지→알림": "시스템", "알림→확인": "사람", "확인→조치": "사람"}  # 구간 이름 : 맡은 쪽
slowest = max(means, key=means.get)  # 값(평균)이 가장 큰 구간의 이름
print(f"[관리자 보고] 가장 오래 걸린 구간은 '{slowest}'(평균 {means[slowest]}초)로 {owners[slowest]}이 맡은 구간이다.")

# ⑤ 구간별 평균을 막대그래프로 저장하고, 문서 5절에 초안으로 넣는다
fig = px.bar(x=list(means.keys()), y=list(means.values()), text=list(means.values()),
             color=list(owners.values()),  # 구간을 맡은 쪽에 따라 색을 나눈다
             color_discrete_map={"시스템": "#ADB5BD", "사람": "#5D77FB"},
             title=f"가장 오래 걸리는 구간은 {slowest}로 평균 {means[slowest]}초이다")
fig.update_layout(xaxis_title="구간", yaxis_title="평균 걸린 시간 (초)", legend_title="담당", width=900, height=420)
os.makedirs("out", exist_ok=True)  # 저장 폴더가 없으면 만든다
fig.write_html("out/p4_alert_gap.html")

opinion = "시스템보다 사람 구간이 훨씬 오래 걸리므로, 장비를 바꾸기보다 확인 담당자와 현장 조치 절차를 먼저 정비해야 한다."  # 내 판단 한 문장
add_section(5, "초안", fig=fig, opinion=opinion)
