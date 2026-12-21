# 슬라이드 10. 실습 - 이벤트 파일 첫 진단
# 사용 범위: pd.read_csv(dtype), shape, columns, isna, sum, nunique, value_counts,
#            pd.to_numeric(errors='coerce'), f-string, 리스트

import pandas as pd

# 주어진 데이터
PATH = "data/events_raw.csv"
REAL_ZONES = 4                                         # 실제 구역 수 (A, B, C, 출입구)

# ① 작업자번호를 글자로 읽어 앞자리 0('0055')이 사라지지 않게 한다
df = pd.read_csv(PATH, dtype={"작업자번호": str})
rows, cols = df.shape                                  # shape = (행 수, 열 수)
print(f"{rows}행 {cols}열")

# ② 열마다 빈칸 수(isna().sum())와 값의 종류 수(nunique())를 한 줄씩 출력
for col in df.columns:
    print(f"{col}: 빈칸 {df[col].isna().sum()}, 종류 {df[col].nunique()}")

# ③ 유형별 건수: 띄어쓰기만 다른 값이 따로 세어지는지 확인
print(df["유형"].value_counts())

# ④ 신뢰도를 숫자로 변환: 숫자가 아닌 값('미측정')은 coerce로 NaN이 된다
score = pd.to_numeric(df["신뢰도"], errors="coerce")
over_one = (score > 1).sum()                           # 0~1 범위를 넘는 값(81, 91 같은 % 단위)
not_number = score.isna().sum() - df["신뢰도"].isna().sum()  # 변환 후 NaN - 원래 빈칸 = 숫자가 아닌 값
print(f"1보다 큰 신뢰도: {over_one} / 숫자가 아닌 값: {not_number}")

# ⑤ 발견한 문제를 리스트에 모은다 (조건에 걸릴 때만 추가)
problems = []
if df["구역"].nunique() > REAL_ZONES:                  # 실제 4곳인데 종류가 더 많으면 표기가 섞인 것
    problems.append("구역 표기가 여러 가지다")
dup = rows - df["이벤트ID"].nunique()                  # 전체 행 수 - 고유 ID 수 = 중복된 행 수
if dup > 0:
    problems.append(f"같은 이벤트ID가 {dup}행 더 있다")
if over_one > 0:                                       # 0~1 값과 % 값이 함께 있음
    problems.append("신뢰도 단위가 섞여 있다")

# 번호를 1부터 붙여 출력
for i in range(len(problems)):
    print(f"{i + 1}. {problems[i]}")
