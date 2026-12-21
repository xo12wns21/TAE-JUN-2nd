import pandas as pd

# 1) CSV 읽기
#    - 작업자번호는 문자열(str)로 읽어야 앞자리 0이 사라지지 않음 (0044 → 44 방지)
#    - comment='#' : 파일 끝의 '# 메모' 줄은 데이터가 아니므로 무시
df = pd.read_csv("data/events_raw.csv", dtype={"작업자번호": str}, comment="#")

# 2) 발생시각을 날짜/시간형으로 변환
#    - format='mixed' : '2026-11-02 06:17:24', '2026/11/02 08:57' 처럼 형식이 섞여 있어도 처리
#    - errors='coerce' : '확인중', 빈칸 같은 잘못된 값은 NaT(결측)로 처리
df["발생시각"] = pd.to_datetime(df["발생시각"], format="mixed", errors="coerce")

# 3) 년도, 월, 일, 시간 컬럼 만들기 (.dt 로 날짜의 각 부분을 꺼냄)
#    - 결측값이 있으면 11.0처럼 소수로 나오므로 Int64(결측 허용 정수)로 변환
df["년도"] = df["발생시각"].dt.year.astype("Int64")
df["월"] = df["발생시각"].dt.month.astype("Int64")
df["일"] = df["발생시각"].dt.day.astype("Int64")
df["시간"] = df["발생시각"].dt.hour.astype("Int64")

# 4) 작업자번호가 0044, 0055인 행만 골라서 필요한 컬럼만 출력
result = df[df["작업자번호"].isin(["0044", "0055"])]
print(result[["작업자번호", "월", "일", "시간", "유형"]])
