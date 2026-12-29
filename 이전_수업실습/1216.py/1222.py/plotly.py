# # groupby # 같은 구역끼리 나누고, 묶음마다 세고, 결과를 하나로 합친다.
# import pandas as pd
 
# df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
#                  dtype={"작업자번호": str}, parse_dates=["시각"])   # 이벤트 기록 읽기
# count = df.groupby("구역").size()                # 구역이 같은 행끼리 묶어 개수 세기
# print(count)
# print("합계:", count.sum(), "/ 전체 행:", len(df))
 
# ranked = count.sort_values(ascending=False)      # 많은 순서로
# print("가장 많은 구역:", ranked.index[0], ranked.iloc[0], "건")

# import pandas as pd

# df = pd.read_csv("data/events.csv", encoding="utf-8-sig",
#                  dtype={"작업자번호": str}, parse_dates=["시각"])
# print(df.info())

# import pandas as pd
 
# df=pd.DataFrame({
#    'dept':['A','B','A','A','B']
#    ,'name':['hong','kim','lee','park','kim']
#    ,'age':[10,20, 10 ,20, 10]
#    ,'addr':['서울','서울','광양','포항','경기']
# })
# print(df)

# result=df.groupby(by=['dept'])['age'].mean() #평균
# print(result)

# result=df.groupby(by='dept')['age'].sum() #합계
# print(result)

# result=df.groupby(by='dept')['age'].count() #개수
# print(result)

# result=df.groupby(by='dept')['age'].max() #최대값
# print(result)

# result=df.groupby(by='dept')['age'].min() #최소값
# print(result)

# result=df.groupby(by=['dept','name'])['age'].count() #그룹별 평균
# sort_data=result.sort_values(ascending=False) #내림차순
# print(sort_data)
# sort_data=result.sort_values(ascending=True) #오름차순 정렬
# print(sort_data)

# #주소별 나이의 평균
# df.groupby(by=['dept','addr'])['age'].mean()
# #부서별,주소별 나이의 합계
# df.groupby(by=['dept','addr'])['age'].sum()
# min(최소), max(최대), count(개수), mean(평균), sum(합계), median(중간값)

import pandas as pd
 
df = pd.read_csv("data/access_log.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
normal = df.groupby("구역").size()               # 기본 : 빈칸은 뺀다
full = df.groupby("구역", dropna=False).size()   # 빈칸도 한 묶음으로
 
print("전체 행:", len(df))
print("기본 합계:", normal.sum())
print("빈칸 포함 합계:", full.sum())
print(full)