# 오늘의 상황 - 경보는 울렸는데 아무도 안감
# 오늘은 파이썬을 이용할 거야 엑셀도 많이 사용하지만 오늘은 파이썬
# 행정안전부 피셜 - 2024년 477대 보고 있음. 하지만 50대만 AI관제에 이용해야 되지만

# 관제시스템 5단계 - 1. 카메라 입력, 2. 감지(사람 신뢰도는 최대 1.0), 3. 판정, 4. 알림, 5. 보고
# 단계표 위험에 대한 원인을 알 수 있음.

# 1. <단계표 만들기> - out 폴더에 stages.html 파일 생성
# import os
# import pandas as pd
# import plotly.graph_objects as go

# stages =[
# {"단계": "카메라 입력", "하는 일": "현장 영상을 서버로 보낸다",
# "담당자": "관제 엔지니어", "확인 항목": "야간 화면에 사람 상자가 나오는가"},
# {"단계": "감지", "하는 일": "사람·안전모·조끼를 찾는다",
# "담당자": "관제 엔지니어", "확인 항목": "주 1회 놓친 장면 수"},
# {"단계": "판정", "하는 일": "구역·시간 조건으로 경보를 정한다",
# "담당자": "안전관리자", "확인 항목": "조건이 작업 표준과 같은가"},
# {"단계": "알림", "하는 일": "경광등·관제 화면·휴대폰으로 알린다",
# "담당자": "관제 요원", "확인 항목": "10초 안에 도착했는가"},
# {"단계": "보고", "하는 일": "조치 기록과 월간 통계를 만든다",
# "담당자": "안전관리자", "확인 항목": "월간 조치 완료율"},
# ]

# df = pd.DataFrame(stages) # 딕셔너리 1개 = 표의 한 줄
# print(df.to_string(index=False))
# print("담당자별 단계 수:", df.groupby("담당자").size().to_dict())

# fig = go.Figure(go.Table(
#     header=dict(values=list(df.columns), fill_color="#5D77FB", font=dict(color="white")), #머리글에 쓸 열 이름 리스트
#    cells=dict(values=[df[c] for c in df.columns], align="left", height=30) #본문(열 단위), 열단위 리스트
# fig.update_layout(title="관제 시스템 단계표 - 단계마다 담당자 1명", width=950, height=420) # 제목, 크기
# os.makedirs("out", exist_ok=True)
# df.to_csv("out/stages.csv", index=False, encoding="utf-8-sig") # 엑셀에서 한글이 안깨지게
# fig.write_html("out/stages.html") #브라우저로 여는 파일 
# fig.show() #주피터에서는 바로 보기, html 파일에서도 실행 가능

# 감지 : 무엇이 보이는가, 판정: 경보를 울릴 것인가, 판정 조건: 현장 규칙 (없으면 오탐 - 점점 무시하게 됨)
# 오탐과 미탐을 줄이는 역할을 잘하자 그게 내가 할 일

# < 판정 조건 붙이기 >
# import os
# import plotly.express as px # 막대 그래프 그리기

# stays =[        #위험구역 안에서 감지된 기록 (초)
# {"사람": "작업자1", "진입": 3, "이탈": 5, "안전모": True},
# {"사람": "작업자2", "진입": 8, "이탈": 20, "안전모": False},
# {"사람": "작업자3", "진입": 12, "이탈": 14, "안전모": False},
# {"사람": "작업자1", "진입": 30, "이탈": 41, "안전모": True},
# {"사람": "작업자4", "진입": 35, "이탈": 37, "안전모": False},
# {"사람": "작업자2", "진입": 50, "이탈": 58, "안전모": False},
# ]

# STAY_LIMIT = 5 #판정 조건 : 5초 이상 머물면

# alerts = []
# for s in stays:
#     stay = s["이탈"] - s["진입"] #머문 시간(초)
#     if stay >= STAY_LIMIT and not s["안전모"]: # 오래 머물고 + 미착용
#         alerts.append(s["사람"])

# no_helmet = len([s for s in stays if not s["안전모"]]) #미착용으로 감지된 수

# fig = px.bar(x=["사람 감지", "미착용 감지", "경보"], y=[len(stays), no_helmet, len(alerts)],
#             text_auto=True, title=f"감지 6건 중 경보는 {len(alerts)}건 - 구역 안 {STAY_LIMIT}초 이상 미착용만") # text_auto=True : 막대 높이 숫자를 자동으로 만들어줌
# fig.update_layout(xaxis_title="", yaxis_title="건수 (건)")
# os.makedirs("out", exist_ok=True)
# fig.write_html("out/alert_rule.html")
# print("경보:", alerts)
# print("막대 높이:", [int(v) for v in fig.data[0].y])
# fig.show()

