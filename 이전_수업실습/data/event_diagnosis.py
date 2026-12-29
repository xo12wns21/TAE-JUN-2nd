import pandas as pd

# ① 작업자번호를 글자(str)로 읽기 → 앞자리 0이 사라지지 않음 ('0025' 유지)
df = pd.read_csv('data/events_raw.csv', encoding='utf-8-sig', dtype={'작업자번호': str})
rows, cols = df.shape                      # shape : (행 수, 열 수)
print(f'① 행 수: {rows}, 열 수: {cols}')

# ② 열마다 빈칸 수(isna().sum())와 값의 종류 수(nunique())를 한 줄씩 출력
print('\n② 열별 빈칸 수 / 값의 종류 수')
for col in df.columns:
    print(f'{col:6} | 빈칸 {df[col].isna().sum():3}개 | 종류 {df[col].nunique():3}개')

# ③ 유형별 건수 확인 (값마다 몇 번 나왔는지 세어줌)
print('\n③ 유형별 건수')
print(df['유형'].value_counts())

# ④ 신뢰도를 숫자로 변환 : 숫자가 아닌 값('미측정' 등)은 errors='coerce'로 NaN 처리
score = pd.to_numeric(df['신뢰도'], errors='coerce')
over_1 = (score > 1).sum()                                   # 1보다 큰 값 수 (0~1 범위 벗어남)
not_num = (score.isna() & df['신뢰도'].notna()).sum()       # 원래 값은 있는데 숫자로 못 바꾼 값 수
print(f'\n④ 신뢰도 1보다 큰 값: {over_1}개, 숫자가 아닌 값: {not_num}개')

# ⑤ 발견한 문제를 리스트에 모아 번호를 붙여 출력
problems = [
    f'구역은 정상 4종류인데 {df["구역"].nunique()}종류로 나옴 (공백·소문자 등 표기 불일치)',
    f'유형에 띄어쓰기만 다른 같은 값이 섞여 있음 ({df["유형"].nunique()}종류)',
    f'신뢰도에 1보다 큰 값 {over_1}건 (% 단위로 잘못 입력)',
    f'신뢰도에 숫자가 아닌 값 {not_num}건',
    f'이벤트ID 중복 {df["이벤트ID"].duplicated().sum()}건 ({rows}행 중 고유값 {df["이벤트ID"].nunique()}개)',
    '발생시각 형식이 섞여 있음 (2026-11-02 / 2026/11/02 등)',
    f'빈칸이 있는 열: {[c for c in df.columns if df[c].isna().sum() > 0]}',
]
print('\n⑤ 정리해야 할 점')
for i, p in enumerate(problems, 1):     # enumerate(..., 1) : 1번부터 번호 붙이기
    print(f'{i}. {p}')
