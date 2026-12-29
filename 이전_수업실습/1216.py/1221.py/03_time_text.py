# 슬라이드 19. 실습 - 시각 변환과 표기 통일
# 사용한 것: pd.to_datetime(errors='coerce', format='mixed'), str.replace, str.upper, dt.hour,
#           df.loc[조건, 열] = 값, isna, value_counts

import pandas as pd

# 주어진 데이터
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})

# ① 발생시각 문자열을 날짜/시각으로 바꿔 '시각' 열을 새로 만든다 (바꿀 수 없는 값은 NaT)
df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")
bad = df["시각"].isna()                                  # 바꾸지 못한 행 표시 (True/False)
print("① 바꾸지 못한 기록:", bad.sum(), "건")              # True 개수 = 바꾸지 못한 건수
print(df.loc[bad, ["이벤트ID", "발생시각"]])               # 해당 행의 이벤트ID와 원래 값 출력

# ② 구역 표기 통일
before = df["구역"].value_counts().size                  # 정리 전 구역 종류 수
df["구역"] = df["구역"].str.replace(" ", "").str.upper()  # 빈칸 제거 후 대문자로 통일 (a구역 → A구역)
after = df["구역"].value_counts().size                   # 정리 후 구역 종류 수
print("② 구역 종류:", before, "→", after)

# ③ 붙여 쓴 '안전모미착용'을 '안전모 미착용'으로 고친다
fix = df["유형"] == "안전모미착용"                         # 고칠 행 표시
df.loc[fix, "유형"] = "안전모 미착용"                      # 조건에 맞는 행의 유형 값을 바꿈
print("③ 고친 유형:", fix.sum(), "건")

# ④ 시각이 있는 기록에만 시간대 열 추가
has = ~df["시각"].isna()                                  # 시각이 있는 행 표시 (isna의 반대)
hour = df["시각"].dt.hour                                 # 시각에서 '시'만 꺼냄
df.loc[has, "시간대"] = "야간"                            # 먼저 시각 있는 행을 모두 '야간'으로
df.loc[has & (hour >= 6) & (hour < 18), "시간대"] = "주간"  # 6시 이상 18시 미만만 '주간'으로 덮어씀
cnt = df["시간대"].value_counts()                         # 주간/야간 건수 세기
print("④ 주간", cnt["주간"], "/ 야간", cnt["야간"])

# ⑤ 주간+야간 합계가 시각이 있는 행 수와 같은지 확인
print("⑤ 합계 확인:", cnt.sum() == has.sum(), has.sum())
