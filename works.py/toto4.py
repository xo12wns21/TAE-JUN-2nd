# 종합 실습 ④. 물류센터 지게차 통로의 관제 시스템 구성도를 그리고, 상자마다 담당자와 확인 항목을 표시해 저장한다
import os  # 저장 경로를 만들기 위해 불러온다
import plotly.graph_objects as go  # 상자와 화살표를 직접 그리기 위해 불러온다
from daily_report import add_section  # 운영안 문서 2절에 넣기 위해 불러온다

# 주어진 데이터
boxes = [
    {"이름": "통로 카메라 2대", "일": "영상 수집", "담당": "관제 엔지니어", "확인": "야간 화질", "사람": False},
    {"이름": "분석 서버", "일": "사람·지게차 감지", "담당": "관제 엔지니어", "확인": "놓친 장면 수", "사람": False},
    {"이름": "판정 규칙", "일": "3m·2초 조건", "담당": "안전관리자", "확인": "통로 규칙과 일치", "사람": False},
    {"이름": "경광등·관제 화면", "일": "경보 알림", "담당": "관제 요원", "확인": "10초 이내 도착", "사람": False},
    {"이름": "현장 조치", "일": "지게차 정지", "담당": "관리감독자", "확인": "조치 완료 기록", "사람": True},
    {"이름": "주간 보고", "일": "건수·조치율", "담당": "안전관리자", "확인": "주간 건수", "사람": True},
]
W, GAP = 1.8, 0.5  # 상자 너비, 간격
FOLDER = os.path.join("safety_note", "day21")

fig = go.Figure()
for i, b in enumerate(boxes):
    x0 = i * (W + GAP)  # 상자의 왼쪽 끝
    center = x0 + W / 2  # 글자를 놓을 상자 가운데

    # ① 상자를 왼쪽에서 오른쪽으로 배치한다, ④ 사람이 하는 단계는 주황, 장치는 파랑으로 칠한다
    line, fill = ("#F08C00", "#FFF3E3") if b["사람"] else ("#5D77FB", "#EEF1FF")
    fig.add_shape(type="rect", x0=x0, x1=x0 + W, y0=0, y1=1, line=dict(color=line, width=2), fillcolor=fill)

    # ② 상자 안에 이름(굵게)과 하는 일을 두 줄로 쓴다
    fig.add_annotation(x=center, y=0.66, text=f"<b>{b['이름']}</b>", showarrow=False, font=dict(size=13))
    fig.add_annotation(x=center, y=0.33, text=b["일"], showarrow=False, font=dict(size=12))

    # ③ 상자 아래에 담당을, 그 아래에 빨간 글자로 확인 항목을 쓴다
    fig.add_annotation(x=center, y=-0.2, text=f"담당: {b['담당']}", showarrow=False, font=dict(size=12))
    fig.add_annotation(x=center, y=-0.43, text=f"확인: {b['확인']}", showarrow=False, font=dict(size=12, color="#D62828"))

    # ① 다음 상자까지 화살표를 그린다 (마지막 상자 뒤에는 그리지 않는다)
    if i < len(boxes) - 1:
        fig.add_annotation(ax=x0 + W, ay=0.5, x=x0 + W + GAP, y=0.5,  # ax·ay가 시작, x·y가 끝
                           xref="x", yref="y", axref="x", ayref="y",  # 시작점도 그래프 좌표로 읽게 한다
                           text="", showarrow=True, arrowhead=3, arrowwidth=2, arrowcolor="#33395C")

total = len(boxes) * (W + GAP) - GAP  # 구성도 전체 너비
fig.update_xaxes(range=[-0.2, total + 0.2], visible=False)  # 축은 필요 없으므로 숨긴다
fig.update_yaxes(range=[-0.7, 1.3], visible=False)
fig.update_layout(title="물류센터 C동 지게차 통로 관제 구성도", width=900, height=320,
                  plot_bgcolor="white", margin=dict(l=10, r=10, t=60, b=10))

# ⑤ 담당자별 상자 수와 사람이 하는 단계를 출력한다
count = {}
for b in boxes:
    count[b["담당"]] = count.get(b["담당"], 0) + 1
people = [b["이름"] for b in boxes if b["사람"]]
print("담당자별 상자 수:", count)
print("사람이 하는 단계:", people)
print("사람 단계 수:", len(people))

# ⑥ 구성도를 저장하고, 문서 2절에 확정으로 넣는다
os.makedirs(FOLDER, exist_ok=True)  # 저장 폴더가 없으면 만든다
fig.write_html(os.path.join(FOLDER, "site_diagram.html"))
print("저장: site_diagram.html")

opinion = f"장치가 경보를 울려도 {', '.join(people)} {len(people)}단계는 사람이 해야 끝나므로, 상자마다 담당자와 확인 항목을 정해 두고 운영을 시작해야 한다."  # 내 판단 한 문장
add_section(2, "확정", fig=fig, opinion=opinion)
