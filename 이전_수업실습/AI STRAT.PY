# import csv  # 출입 기록이 쉼표로 나뉜 표라서, 한 줄을 칸 이름과 값으로 읽으려고 가져온다


# def load_access(path):
#     # with는 읽기가 끝나면 파일을 알아서 닫는다. utf-8은 한글 구역 이름이 깨지지 않게 한다.
#     with open(path, "r", encoding="utf-8") as f:
#         # 첫 줄(시각,사번,구역...)을 키로 쓰면 나중에 r["방향"], r["구역"]으로 꺼낼 수 있다.
#         return list(csv.DictReader(f))

# ㄴㄴ# 1차 점검
# # 시그니처: count_entries_by_zone(rows) → (구역별 건수, 가장 붐빈 구역)
# # 입력: load_access가 만든 딕셔너리 리스트. 필요한 칸은 "방향"과 "구역"
# # 외부 라이브러리: 이 함수 안에서는 추가 라이브러리를 쓰지 않는다
# # 핵심 로직: IN만 세고, 횟수가 가장 큰 구역 이름을 고른다
# # 예외: 입장이 한 건도 없으면 max()가 빈 딕셔너리에서 오류가 난다. 이 기록에는 입장이 있다.
# def count_entries_by_zone(rows):
#     counts = {}  # 구역 이름 → 입장 횟수. 기록에 나온 구역만 넣으려고 미리 비워 둔다
#     for r in rows:  # 출입 한 줄씩 본다
#         if r["방향"] != "IN":  # OUT은 퇴장이라 입장 건수에 넣으면 횟수가 늘어난다
#             continue  # 퇴장 줄은 세지 않고 다음 줄로 넘어간다
#         zone = r["구역"]  # 어느 구역으로 들어왔는지 꺼낸다
#         counts[zone] = counts.get(zone, 0) + 1  # 처음 보는 구역은 0에서 시작해 1을 더한다
#     top = max(counts, key=counts.get)  # 이름 순이 아니라 횟수가 가장 큰 구역을 고른다
#     return counts, top  # 건수 표와 1등 구역을 같이 돌려준다


# rows = load_access("data/access_log.csv")  # 같은 폴더의 data 안 출입 기록을 읽는다
# counts, top = count_entries_by_zone(rows)  # 입장만 모아 구역별 건수와 1등을 받는다
# print("구역별 입장:", counts)  # 확인: A 4, B 3, D 3, C 3 (나온 순서대로)
# print("가장 붐빈 구역:", top)  # 확인: A구역이 4번으로 가장 많다

