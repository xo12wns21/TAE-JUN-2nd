import pandas as pd

# 주어진 데이터 (작업자번호는 앞자리 0이 사라지지 않게 문자열로 읽기)
df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})

# ① A구역 + 위험구역 침범 행만 고르고, 열은 세 개만 꺼내기
a = df.loc[(df["구역"] == "A구역") & (df["유형"] == "위험구역 침범"), ["이벤트ID", "발생시각", "신뢰도"]]
print("① A구역 침범:", len(a), "건")   # len으로 건수 세기
print(a.head(3))                         # 앞 3행만 보기

# ② B 또는 C구역(isin) + 안전모 미착용 + 작업자번호가 비어 있지 않은(notna) 행
b = df.loc[df["구역"].isin(["B구역", "C구역"]) & (df["유형"] == "안전모 미착용") & df["작업자번호"].notna()]
print("② B·C구역 안전모:", len(b), "건")

# ③ iloc는 위치로 꺼냄: 0은 첫 행, -1은 마지막 행
print("③ 첫 행", df.iloc[0]["이벤트ID"], "/ 마지막 행", df.iloc[-1]["이벤트ID"])

# ④ 작업자번호 0052 행을 골라 발생시각 순서로 정렬
w = df.loc[df["작업자번호"] == "0052", ["이벤트ID", "발생시각", "유형"]].sort_values("발생시각")
print("④ 0052번:", len(w), "건")
print(w)

# ⑤ iloc[1]은 '두 번째 위치' 행, loc[1]은 '이름표(인덱스)가 1인' 행
print("⑤ iloc[1]:", a.iloc[1]["이벤트ID"], "/ 이름표 1이 있나:", 1 in a.index)
print("정리: 걸러 내도 처음 이름표는 그대로 남아, 순서와 이름표가 달라진다.")
