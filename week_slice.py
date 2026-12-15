import numpy as np

# 행 순서가 구역 이름이라, 이름으로 행 번호를 찾으려고 리스트로 둔다
zones = ["A구역", "B구역", "C구역", "D구역"]
# 열 순서가 월~금이라, 요일 이름으로 열 번호를 찾는다
days = ["월", "화", "수", "목", "금"]
# 한 칸은 그 구역·그 요일의 위반 건수다
week = np.array([[3, 1, 4, 2, 0],
                 [2, 2, 1, 5, 3],
                 [0, 1, 0, 1, 2],
                 [1, 0, 2, 4, 1]])

# ① 행이 4, 열이 5인지 표 크기로 먼저 확인한다
print("표 크기:", week.shape)
# B구역이 몇 번째 행인지 이름으로 찾는다
b_row = zones.index("B구역")
# 목요일이 몇 번째 열인지 이름으로 찾는다
thu_col = days.index("목")
# 행과 열을 동시에 집어 B구역 목요일 칸 하나만 꺼낸다
print("B구역 목요일:", week[b_row, thu_col])

# ② C구역 행 번호. 한 주는 그 행 전체다
c_row = zones.index("C구역")
# 행만 자르면 월부터 금까지 다섯 칸이 나온다
c_week = week[c_row]
# 다섯 칸을 더해야 C구역 일주일 합이 된다
print("C구역 한 주:", c_week, "합", c_week.sum())
# 금요일 열 번호. 전 구역은 이 열을 세로로 읽는다
fri_col = days.index("금")
# 모든 행에서 금요일 열만 꺼낸다
print("금요일 전 구역:", week[:, fri_col])

# ③ A부터 B까지라 끝 행은 B 다음 번호다. 슬라이스 끝은 포함되지 않는다
ab_end = zones.index("B구역") + 1
# 월부터 수까지라 끝 열은 수 다음 번호다
wed_end = days.index("수") + 1
# A·B 두 행과 월·화·수 세 열만 부분 표로 자른다
ab_mon_wed = week[zones.index("A구역"):ab_end, days.index("월"):wed_end]
# 부분 표 옆에 크기를 붙여 (2, 3)인지 같이 본다
print("A·B 월~수:")
print(ab_mon_wed, ab_mon_wed.shape)

# ④ 목요일 열만 모으면 구역별 목요일 건수가 된다
thursday = week[:, thu_col]
# 가장 큰 값이 있는 행 번호를 argmax로 받는다
top_row = np.argmax(thursday)
# 행 번호를 구역 이름으로 바꾸고, 그 칸의 건수를 같이 적는다
print("목요일 최다:", zones[top_row], thursday[top_row], "건")

# ⑤ D구역 행과 화요일 열을 이름으로 찾는다
d_row = zones.index("D구역")
tue_col = days.index("화")
# 화요일 0건을 2건으로 고친다. 이 칸만 바뀐다
week[d_row, tue_col] = 2
# 고친 뒤 D구역 한 주를 다시 꺼내 월~금이 맞는지 본다
print("수정 후 D구역:", week[d_row])
