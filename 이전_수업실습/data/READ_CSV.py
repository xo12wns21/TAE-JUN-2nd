# import pandas as pd

# df=pd.read_csv('data/events_raw.csv', encoding='utf-8-sig')

# # print(df)
#print(df.shape) # 행과 열의 개수 (128,7)
#print(df.info()) # 데이터 타입 확인
#print(df.columns) # 열의 이름
# print(list(df.columns)) # 열의 이름
#print(df.columns.tolist()) # 열의 이름 더 많이 씀
#print(df.head()) # 처음 5개 행 출력
#print(df.index) # 인덱스 번호
#print(df.tail()) # 마지막 5개 행 출력 tail(n) : n개 만큼
#print(df.sample(n=5)) # 랜덤으로 5개 행 출력 sample(n) : n개 만큼
#print(type(df)) # 데이터 타입 확인
#print(type(df['구역'])) # 데이터 타입 확인
#print(df['유형'])
#print(df['유형'].unique()) # 유형 종류 확인
#print(df[['이벤트ID','발생시각','유형']].head(2)) # 이벤트ID, 발생시각, 유형 출력

# print(help(pd.to_numeric))

#신뢰도 자료를 숫자로 바꾸고 , 평균하고 중앙값을 출력하고(mean, median), describe() 이용하여 전체 파악
# 1) 신뢰도를 숫자로 변환 ('미측정' 같은 글자는 errors='coerce' 로 NaN 처리)
# df['신뢰도'] = pd.to_numeric(df['신뢰도'], errors='coerce')

# # 2) 91, 81 처럼 % 단위로 잘못 들어간 값은 100으로 나눠 0~1 범위로 맞춤
# df.loc[df['신뢰도'] > 1, '신뢰도'] = df['신뢰도'] / 100

# print('결측치 개수 :', df['신뢰도'].isna().sum())

# # 3) 평균, 중앙값 (NaN은 자동으로 빼고 계산)
# print('평균   :', round(df['신뢰도'].mean(), 3))
# print('중앙값 :', df['신뢰도'].median())

# # 4) describe() 로 전체 파악
# print(df['신뢰도'].describe())

# print("------------------------")
# check_data=df['신뢰도'].dtypes
# print(check_data)

# score = pd.to_numeric(df['신뢰도'], errors='coerce')
# print(score)

# mean_date = score.mean()
# max_date = score.max()
# min_date = score.min()
# median_date = score.median()

# print(mean_date.round(2), max_date.round(2), min_date.round(2), median_date.round(2))

# print(score.describe().round(2))
# print("------------------------")
# # 작업자번호가 숫자(25.0)로 읽혀 앞의 0이 사라졌으므로,
# # 앞에 '0000'을 붙인 뒤 오른쪽(right) 4글자만 잘라 '0025' 형태로 맞춤
# worker = '0000' + df['작업자번호'].astype('Int64').astype(str)
# df['작업자번호'] = worker.str[-4:]   # right(4) : 오른쪽 4글자

# result = df[(df['작업자번호'] == '0025') | (df['작업자번호'] == '0040')]
# print(result[['이벤트ID', '발생시각', '구역', '작업자번호']])

# right = df.copy()
# right['작업자번호'] = ('0000' + right['작업자번호'].astype('Int64').astype(str)).str[-4:]  # 오른쪽(right) 4글자

# COND1 = (right['작업자번호'] =='0025')
# COND2 = (right['작업자번호'] =='0040')
# result = right[COND1 | COND2][['이벤트ID', '발생시각', '구역', '작업자번호']]
# print(result)

# result= (COND1 | COND2).sum()
# print("자료개수",result)

# result2= len(right[COND1 | COND2])
# print(result2)

# print((right["작업자번호"]=='0025').sum())

# date = right[right["작업자번호"]=='0025']
# print(date)
# print(len(date))