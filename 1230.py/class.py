# 1. < 조항표 만들기 >
# import os
# import pandas as pd
# import plotly.graph_objects as go

# articles = [  # 관제와 닿는 조항 (요약)
# {"법령": "산업안전보건법", "조항": "제36조", "의무 주체": "사업주", "내용": "위험성평가 실시·기록"},
# {"법령": "산업안전보건법", "조항": "제38조", "의무 주체": "사업주", "내용": "추락·끼임 등 안전조치"},
# {"법령": "산업안전보건법", "조항": "제51조", "의무 주체": "사업주", "내용": "급박한 위험 시 작업중지"},
# {"법령": "중대재해처벌법", "조항": "제4조", "의무 주체": "경영책임자", "내용": "안전보건관리체계 구축·이행"},
# {"법령": "중대재해처벌법", "조항": "시행령 제4조", "의무 주체": "경영책임자", "내용": "위험요인 확인·개선 반기 점검"},
# {"법령": "개인정보 보호법", "조항": "제25조", "의무 주체": "개인정보처리자", "내용": "영상기기 설치·운영 제한"},
# ]

# df = pd.DataFrame(articles) #표 만들기
# print(df.to_string(index=False))
# print("법령별 조항 수:", df.groupby("법령").size().to_dict())
# print("의무 주체별:", df.groupby("의무 주체").size().to_dict())

# fig = go.Figure(go.Table(header=dict(values=list(df.columns), fill_color="#5D77FB", font=dict(color="white", size=13)),
#                         cells=dict(values=[df[c] for c in df.columns], align="left", height=30)))
# fig.update_layout(title="관제와 닿는 조항 - 의무 주체가 법마다 다르다", width=950, height=380)
# os.makedirs("out", exist_ok=True)
# df.to_csv("out/articles.csv", index=False, encoding="utf-8-sig")
# fig.write_html("out/law_table.html") # 브라우저로 여는 파일
# fig.show() # 주피터에서는 바로 보기

# 2. < 시행 일정 계산 >
# import os
# import pandas as pd
# import plotly.express as px

# cal = pd.read_csv("data/law_calendar.csv", encoding="utf-8-sig", parse_dates=["시행일"])
# TODAY = pd.Timestamp("2026-12-21") # 기준일 (수업 날짜로 바꿔 쓴다)

# cal["남은 날"] = (cal["시행일"] - TODAY).dt.days # 시행일 - 기준일 = 남은 날 (음수면 이미 시행)
# cal["상태"] = ["시행 중" if d <= 0 else "시행 예정" for d in cal["남은 날"]]
# print(cal[["제도", "시행일", "남은 날", "상태"]].to_string(index=False))

# coming = cal[cal["상태"] == "시행 예정"]
# print("다음 시행:", coming.iloc[0]["제도"], coming.iloc[0]["남은 날"], "일 남음")

# fig = px.bar(coming, x="제도", y="남은 날", text="남은 날",
#             title=f"시행 예정 {len(coming)}건 - 첫 번째는 {coming.iloc[0]['남은 날']}일 뒤 위험성평가 과태료")
# fig.update_layout(xaxis_title="", yaxis_title="남은 날 (일)", width=900, height=450)
# os.makedirs("out", exist_ok=True)
# fig.write_html("out/law_calendar.html")
# print("막대 높이:", [int(v) for v in fig.data[0].y])

# 3. < 대응표 만들기 > - 실습으로 대체
# 4. < 미조치 경보 찾기 > - 실습으로 대체

# 5. < 영상 요청 판정 >
# import os
# import pandas as pd
# import plotly.graph_objects as go

# def decide(r):  # 요청 한 건 → (판정, 조건)
#      if "근태" in r["목적"]: return "거절", "설치 목적(안전) 밖 이용"
#      if r["본인 영상"] == "Y": return "허용", "10일 이내, 다른 사람은 가림"
#      if r["법적 근거"] == "Y": return "허용", "필요한 시간·카메라만, 제공 기록" # 영장·조사 권한
#      if r["동의"] == "Y" or r["비식별"] == "Y": return "조건부", "동의 범위 또는 가린 영상만"
#      return "보류", "개인정보 보호책임자 검토"   # 위 어디에도 해당하지 않으면

# reqs = pd.read_csv("data/video_requests.csv", encoding="utf-8-sig")
# results = [decide(reqs.loc[i]) for i in range(len(reqs))] # 줄마다 decide 실행
# reqs["판정"], reqs["조건"] = [x[0] for x in results], [x[1] for x in results]
# print(reqs[["요청ID", "요청자", "목적", "판정", "조건"]].to_string(index=False))

# color = {"허용": "#E7F5EC", "조건부": "#FFF4E5", "보류": "#F1F3F5", "거절":"#FFD6D6"}
# cols = ["요청ID", "요청자", "목적", "판정", "조건"]
# fig = go.Figure(go. Table(columnwidth=[70, 150, 170, 70, 230], header =dict(values=cols, fill_color="#33395C",
#      font=dict(color="white")), cells=dict(values=[reqs[c] for c in cols], align="left", height=30,
#      fill_color=[[color[j] for j in reqs["판정"]]] * len(cols))))
# fig.update_layout(title="영상 요청 검토 - 누가, 무엇에 쓰려는지가 판정을 바꾼다", width=1000, height=470)
# os.makedirs("out", exist_ok=True)
# fig.write_html("out/video_request.html")

# 6. < 보관 기간 적용 > - 실습으로 대체