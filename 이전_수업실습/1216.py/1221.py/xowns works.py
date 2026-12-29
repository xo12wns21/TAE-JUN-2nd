# 오늘의 배운 내용 : 판다스(Pandas)
import pandas as pd

df=pd.DataFrame(data=[[1,'hong',10],
              [2, 'park',25]
              ,[3, 'kim',20]
              ,[4, 'park',20]
              ,[5, 'kim',20]
              ,[6, 'lee',20]]
              , index=['a1','a2','a3','a4','a5','a6'] 
              , columns=['no','name','age'])
# # print(df)

# # print(df[['name','age']])

# # data=df.loc[["a1","a3","a4"]]
# # print(data)

# # 문제: B와 C구역의 이벤트ID, 발생시각, 구역, 유형을 출력하시오.
# # ev = pd.read_csv('data/events_raw.csv', encoding='utf-8-sig', dtype=str)
# # ev['구역'] = ev['구역'].str.replace(' ', '').str.upper()   # 'B구역 ', ' B구역' 같은 공백 정리
# # bc = ev[ev['구역'].isin(['B구역', 'C구역'])]
# # print(bc[['이벤트ID', '발생시각', '구역', '유형']])

# #20점 점수를 100점으로 바꾸세요
# df.loc[df["age"]==20,"age"]=100
# print(df)

# import pandas as pd
 
# df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})
# print(df['유형'].value_counts())
# target = df["유형"] == "안전모미착용"            # 띄어쓰기가 빠진 행
# print("고치기 전:", target.sum(), "건")
 
# df.loc[target, "유형"] = "안전모 미착용"         # [행 조건, 열] = 새 값
# print("고친 뒤:", (df["유형"] == "안전모미착용").sum(), "건")
 
# df["확인"] = "-"                                 # 새 열 만들기
# df.loc[df["구역"].isna(), "확인"] = "구역 확인 필요"
# print(df.loc[df["확인"] != "-", ["이벤트ID", "구역", "확인"]])

import pandas as pd
df=pd.DataFrame({'name':['a1','a2','a3','a4']
                 ,'kor':[90,100,80,85]
                 ,'eng':[100,100,80,90]
                 })
print(df)

sort_df=df.sort_values(by='kor',ascending=False) #내림차 정렬
sort_df=df.sort_values(by='kor',ascending=True) #오름차 정렬
print(sort_df)