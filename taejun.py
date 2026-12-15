#remove - 첫 일치하는 값 삭제, 없으면 ValueError -> 검사 후
# pop - 지정 위치 항목을 꺼내서 반환 .pop(0), (1), (2),pop() 생략시 마지막 항목 꺼내짐
# del - 지정 위치 항목을 삭제, clear - 모든 항목을 삭제

# workers = ['홍길동', '이순신', '유관순']
# workers.remove('이순신')
# print(workers) # ['홍길동', '유관순']

# workers = ['홍길동', '이순신', '유관순']
# del workers[0]
# print(workers) - 그냥 아예 없어짐 그래서 좀 위험하긴 해

# a = [1,2,3,4,5]
# a.clear()
# print(a)

# 슬라이드 13. 실습 - remove·pop으로 안전 삭제하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
# ① "박관리", "홍길동"을 차례로 지우되, 명단에 있을 때만 지운다
# 있으면 "○ 삭제", 없으면 "○ 없음"
# ② 처리 큐가 빌 때까지 앞에서부터 하나씩 꺼내 "처리: ○" 출력
# ③ 로그 0번을 del로 지우고 출력, clear로 모두 지우고 출력
#
# 확인: 없는 값을 그냥 remove하면 ValueError가 난다

# workers = ["김안전", "이작업", "박관리"]

# # (1) 없는 값을 지우면 에러 → in으로 먼저 확인
# for target in ["박관리", "홍길동"]:
#     if target in workers:
#         workers.remove(target)
#         print(f"{target} 삭제")
#     else:
#         print(f"{target} 없음")
# print(workers)

# # (2) pop으로 처리 큐 비우기
# queue = ["A", "B", "C"]
# while len(queue) > 0:
#     print(f"처리: {queue.pop(0)}")

# # (3) del과 clear
# logs = ["로그1", "로그2", "로그3"]
# del logs[0]
# print(logs)
# logs.clear()
# print(logs)


# 슬라이드 15. 실습 - 검색 메서드 활용하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① count는 완전히 같은 값만 센다는 것을 확인 ("정상" → 0)
#   ② "정상"이 들어 있는 이벤트 수를 for + in으로 세어 "정상 ○건"
#   ③ "09:15 위험"의 첫 위치를 index로 찾아 "첫 위험: ○번"
#   ④ 카메라 로그에서 CAM01~03 각각의 등장 횟수를 "CAM○○: ○회"
#
#   확인: 정상 2건, 첫 위험 1번, CAM01 2회

# events = ["09:00 정상", "09:15 위험",
#           "09:30 정상", "09:45 PPE미착용"]

# # (1) count는 '완전히 같은' 것만 센다
# print(events.count("정상"))         # 0 : "09:00 정상"과 "정상"은 다르다

# # (2) 부분 일치는 for + in 으로
# normal = 0
# for e in events:
#     if "정상" in e:
#         normal += 1
# print(f"정상 {normal}건")

# # (3) index로 첫 위치
# print(f"첫 위험: {events.index("09:15 위험")}번")

# # (4) 카메라별 발생 횟수
# cam_logs = ["CAM01", "CAM03", "CAM01", "CAM02"]
# for cam in ["CAM01", "CAM02", "CAM03"]:
#     print(f"{cam}: {cam_logs.count(cam)}회")





# 슬라이드 17. 실습 - sorted로 점수 정렬하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
# ① sorted로 오름차순 asc, 내림차순 desc를 새로 만든다
# ② 원본 scores가 그대로인지 출력해서 확인
# ③ 내림차순에서 상위 3개 top_3를 슬라이싱으로
# ④ 평균을 소수점 첫째 자리까지 출력
# ⑤ 이름 명단은 sort로 원본을 직접 정렬
#
# 확인: 상위 3 [92, 88, 85]

# scores = [78, 85, 65, 92, 70, 88, 73]

# # (1) sorted : 새 리스트
# asc = sorted(scores) # 오름차순
# desc = sorted(scores, reverse=True) # 내림차순
# print(asc)
# print(desc)
# print("원본:", scores)

# # (2)(4) 상위·하위 3개
# top_3 = asc[:3]
# bottom_3 = desc[-3:]
# print(f"상위 3: {top_3}, 하위 3: {bottom_3}")
# print(f"평균: {sum(scores) / len(scores):.1f}")

# # (3) 이름 정렬
# names = ["정안전", "김안전", "박관리"]
# names.sort()
# print(names)


# 슬라이드 19. 실습 - 70점 이상 작업자 추출
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 70점 이상만 고르기: 반복문 버전과 컴프리헨션 버전 결과가 같아야 한다
#   ② 모든 점수에 +5 보너스를 더한 새 리스트
#   ③ 이름 중 "김"으로 시작하는 사람만 고르기 (첫 글자 인덱싱)
#
#   확인: 70점 이상 5개, 김씨 2명

# scores = [78, 85, 65, 92, 70, 60, 95, 55]

# # (2) 반복문 vs 컴프리헨션 : 같은 결과
# high_loop = []
# for s in scores:
#     if s >= 70:
#         high_loop.append(s)
# high = [s for s in scores if s >= 70]
# print(high_loop)
# print(high)

# # (3) 변환 : 모두 +5 보너스
# bonus = [s + 5 for s in scores]
# print(bonus)

# # (4) 이름 처리 : 김씨만
# workers = ["김안전", "박관리", "김작업", "이점검"]
# kim = [w for w in workers if w[0] == '김']
# print(kim)

# # (5) 스코어 바꾸기
# # scores 에서 70점이 넘으면 '합격', 미만이면 '불합격'으로 값을 변경



# 슬라이드 21. 실습 - 카메라×시간 매트릭스
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 카메라 3대 × 시간 5칸 점수표를 표 형식으로 출력
#   ② 카메라별 평균: 한 줄(행)을 꺼내 평균, 소수점 첫째 자리
#   ③ 시간대별 합계: 같은 칸(열)을 카메라마다 더한다
#
#   확인: CAM03 평균 41.6, 13시 합계 231

# scores = [[15, 22, 18, 35, 78],   # CAM01
#           [10, 15, 12, 28, 65],   # CAM02
#           [20, 30, 25, 45, 88]]   # CAM03
# cams = ["CAM01", "CAM02", "CAM03"]
# hours = ["09시", "10시", "11시", "12시", "13시"]

# # (2) 표 형식 출력
# header = "     "
# for h in hours:
#     header += f" {h}"
# print(header)
# for i in range(len(scores)):
#     line = cams[i]
#     for v in scores[i]:
#         line += f" {v:>3}"
#     print(line)

# # (3) 카메라별 평균 (줄 단위)
# for i in range(len(scores)):
#     row = scores[i]
#     print(f"{cams[i]}: 평균 {sum(row) / len(row):.1f}")

# # (4) 시간대별 합계 (칸 단위)
# for j in range(len(hours)):
#     total = 0
#     for i in range(len(scores)):
#         total += scores[i][j]
#     print(f"{hours[j]} 합계 {total}")

# Cam에 합계 구하기

# for j in range(len(cams)):
#     total = 0
#     for i in range(len(scores[j])):
#         total += scores[j][i]
#     print(f"{cams[j]} 합계 {total}")



# 슬라이드 23. 실습 - 참조와 복사 확인하기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① b = a 로 만든 b에 추가하면 a도 바뀌는지 확인
#   ② 세 가지 방법으로 a를 복사: 슬라이싱 / list() / .copy()
#      c1에 99를 추가해도 a는 그대로인지 확인
#   ③ 기본 명단 base를 지키면서 오늘 투입 명단 today만 복사해서
#      "이작업"을 빼고 둘 다 출력
#
#   확인: 기본 명단에는 이작업이 남아 있어야 한다

# a = [1, 2, 3]
# b = a
# b.append(4)
# print(a, b)          # 둘 다 바뀐다

# # (2) 복사 세 가지
# c1 = a[:]
# c2 = list(a)
# c3 = a.copy()
# c1.append(99)
# print(a, c1, c2, c3)  # a는 그대로

# # (3) 원본 명단을 지키며 오늘 투입 명단만 바꾸기
# base = ["김안전", "이작업", "박관리"]
# today = base[:]
# today.remove("이작업")
# print("기본 명단:", base)
# print("오늘 투입:", today)

# 슬라이드 26. 실습 - (x, y) ROI 4꼭짓점 다루기 
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① ROI 네 꼭짓점을 (x, y) 튜플로 만든다 (왼쪽 위는 (100, 100))
#   ② 폭 = 오른쪽 위 x - 왼쪽 위 x, 높이 = 왼쪽 아래 y - 왼쪽 위 y
#   ③ 꼭짓점 4개를 리스트로 묶어 하나씩 출력
#   ④ 튜플은 고칠 수 없으니 왼쪽 위를 (0, 100)으로 새로 만든다
#
#   확인: 폭 200, 높이 150

# top_left = (100, 100)
# top_right = (300, 100)
# bottom_left = (100, 250)
# bottom_right = (300, 250)

# width = top_right[0] - top_left[0]
# height = bottom_left[1] - top_left[1]
# print(f"폭: {width}, 높이: {height}")

# # (2) 꼭짓점 4개를 리스트로 묶기
# corners = [top_left, top_right, bottom_right, bottom_left]
# for c in corners:
#     print(c)

# # (3) 튜플은 못 바꾼다 → 새 튜플을 만든다
# # top_left[0] = 0          # 주석을 풀면 TypeError
# top_left = (0, 100)
# print("새 왼쪽 위:", top_left)

# 슬라이드 28. 실습 - 튜플 언패킹으로 값 받기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 점수 리스트의 최저·최고를 한 줄로 두 변수에 받는다
#   ② a, b 두 값을 한 줄로 서로 바꾼다
#   ③ (이름, 점수) 튜플 리스트를 for에서 바로 두 변수로 풀어 "이름: 점수"
#   ④ 꼭짓점 좌표를 for x, y 로 풀어 "(x, y)" 출력
#
#   확인: ② 실행 후 a는 CAM02

# scores = [78, 85, 65, 92]
# mn, mx = min(scores), max(scores)
# print(f"최저 {mn}, 최고 {mx}")

# # (2) 두 값 바꾸기
# a, b = "CAM01", "CAM02"
# a, b = b, a
# print(a, b)

# # (3) (이름, 점수) 리스트 순회
# worker_data = [("김안전", 78), ("이작업", 85)]
# for name, score in worker_data:
#     print(f"{name}: {score}")

# # (4) 꼭짓점 좌표 순회
# corners = [(100, 100), (300, 100), (300, 250), (100, 250)]
# for x, y in corners:
#     print(f"({x}, {y})")


# array = [1, 2, 3]
# x, y, z = array
# print(x, y, z)



#슬라이드 29 실습

#조건
# events = ["09:15 CAM03 위험", "09:00 CAM01 정상"]
# # 끝에 추가하기
# events.append("10:15 CAM02 정상")
# events.append("09:40 CAM01 위험")
# #시간순으로 정렬하기
# events.sort()
# print(f"시간 순: {events}")
# #위험 출력 코딩
# danger = [e for e in events if "위험" in e]
# print(f"위험: {danger}")
# #정상 제외 출력 코딩
# a = [e for e in events if "정상" not in e]
# print(f"정상 제외: {a}")
# #남은 n건 중 CAM01 n건 출력
# cam01 = [e for e in a if "CAM01" in e]
# print(f"남은 {len(a)}건 중 CAM01 {len(cam01)}건")

# access_log = [
#     ("09:00", "김안전", "입장", "정문"),
#     ("09:05", "이작업", "입장", "정문"),
#     ("09:12", "김안전", "이동", "고압설비실"),
#     ("09:20", "박관리", "입장", "정문"),
#     ("09:28", "이작업", "이동", "고압설비실"),
#     ("09:35", "이작업", "퇴장", "정문"),
#     ("09:40", "박관리", "퇴장", "정문"),
# ]
# danger_zones = {"고압설비실"}

# inside = set()
# paths = {}
# visitors = {}

# # 입장 퇴장 추적
# for time, name, action, zone in access_log:
#     if action == "입장":
#         inside.add(name)
#     elif action == "퇴장":
#         inside.discard(name)

#     paths.setdefault(name, []).append((time, zone))
#     visitors.setdefault(zone, set()).add(name)

# danger_people = set()
# for zone in danger_zones:
#     danger_people |= visitors.get(zone, set())

# print(f"현재 안: {sorted(inside)}")
# for name, route in paths.items():
#     line = " → ".join(zone for _, zone in route)
#     print(f"{name}: {line}")
# print(f"위험구역 방문자: {sorted(danger_people)}")
# print(f"지금 확인할 사람: {sorted(inside & danger_people)}")

print("hello world")