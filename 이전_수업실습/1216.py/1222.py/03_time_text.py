import pandas as pd

# 주어진 데이터
# (csv 맨 끝에 '#'으로 시작하는 메모 줄이 있어서 comment="#"로 읽지 않게 함)
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str}, comment="#")

# ① 시각 열 새로 만들기
# 모양이 섞인 문자열을 날짜로 바꾸고, 바꿀 수 없는 값은 NaT(빈 값)로 둔다
df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")
# 시각이 비어 있는(=바꾸지 못한) 행만 골라낸다
bad = df["시각"].isna()
print("① 바꾸지 못한 기록:", bad.sum(), "건")
# 바꾸지 못한 행의 이벤트ID와 원래 값을 함께 보여준다
print(df.loc[bad, ["이벤트ID", "발생시각"]])

# ② 구역 표기 통일
# 정리 전 구역 종류 수를 기억해 둔다
before = len(df["구역"].value_counts())
# 빈칸(" ")을 없애고 영어를 대문자로 바꾼다 (예: "a 구역" → "A구역")
df["구역"] = df["구역"].str.replace(" ", "").str.upper()
# 정리 후 구역 종류 수
after = len(df["구역"].value_counts())
print("② 구역 종류:", before, "→", after)

# ③ 유형 표기 고치기
# '안전모미착용'으로 잘못 적힌 행을 찾는다
wrong = df["유형"] == "안전모미착용"
# 찾은 행의 유형을 올바른 표기로 바꾼다
df.loc[wrong, "유형"] = "안전모 미착용"
print("③ 고친 유형:", wrong.sum(), "건")

# ④ 시간대 열 추가
# 시각에서 '시'만 꺼낸다
hour = df["시각"].dt.hour
# 시각이 있는 행은 일단 모두 '야간'으로 둔다
df.loc[~bad, "시간대"] = "야간"
# 그중 6시 이상 18시 미만이면 '주간'으로 바꾼다
df.loc[(hour >= 6) & (hour < 18), "시간대"] = "주간"

# ⑤ 주간·야간 건수 확인
count = df["시간대"].value_counts()
print("④ 주간", count["주간"], "/ 야간", count["야간"])
# 주간+야간 합이 시각이 있는 행 수와 같은지 비교한다
total = count["주간"] + count["야간"]
print("⑤ 합계 확인:", total == (~bad).sum(), total)
