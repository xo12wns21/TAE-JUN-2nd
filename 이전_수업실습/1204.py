# 리스트가 필요한 이유 score = [변수] - [묶음, 배열]이게 바로 리스트

# score = [78, 85, 92, 65, 70]
# workers = ["김안전","이작업", "박관리"]
# empty = []

# print(score[0]) - 78이 나옴
# print(score[-1]) - 70이 나옴(-1은 마지막 숫자 가지고 와줌)

# score[0] = 100 - 이거는 첫번째 숫자를 100으로 바꿔줌
# print(score) - [100, 85, 92, 65, 70]이 나옴
# print(len(empty)) - 0이 나옴
# print(len(score)) - 5이 나옴



# 아래 [조건]을 읽고 ____ 자리를 채우세요.

#

# [조건]

# ① 명단 workers의 전체 인원을 "전체: ○명"으로 출력

# ② 인덱싱으로 첫 번째와 마지막 작업자를 "첫: ○, 마지막: ○"으로 출력

# (마지막은 길이를 몰라도 꺼낼 수 있는 번호로)

# ③ for로 모든 작업자를 " - 이름" 형식으로 출력

# ④ 2번 자리 작업자를 "김관리"로 바꾼 뒤 명단 전체 출력

#

# 확인: 2번 자리는 세 번째 사람이다 (번호는 0부터)

# workers = ["김안전", "이작업", "박관리", "정안전"]

# print(f"전체: {len(workers)}명")

# # (2) 인덱싱으로 한 명씩

# print(f"첫: {workers[0]}, 마지막: {workers[-1]}")

# print(f"두 번째: {workers[1]}")

# # (3) for로 전체 출력

# for w in workers:

#  print(f" - {w} 님")

# # (4) 값 수정 : 2번 자리 작업자 교체

# workers[2] = "김관리"

# print(workers)

#리스트 슬라이싱 리스트[시작:끝:스텝]

# score = [78, 85, 92, 65, 70]
# print("-"*10)
# print(score[0:3]) # [78, 85, 92]이 나옴
# print(score[:3])  #  [85, 92, 65]이 나옴
# print(score[-3:]) # [92, 65, 70]이 나옴 (뒤에서부터 가지고 옴)
# print(score[::2]) # [85, 65]이 나옴
# print(score[::-1]) # [70, 65, 92, 85, 78]이 나옴(역순)
# score[1:3] = [88, 95, (더 쓰게 되면 집어넣어짐)] # [88, 95]로 바꿔줌





# 슬라이드 7. 실습 - 슬라이싱으로 마지막 5건 추출 (학생용)
#
# [조건]
#   ① 이벤트 6건 중 처음 3건을 first_3에
#   ② 마지막 5건을 recent_5에 (뒤에서부터 세는 번호 사용)
#   ③ 최근 것부터 거꾸로 정렬된 목록을 reversed_e에
#   ④ 최근 5건은 한 줄에 하나씩, 가장 최근 이벤트는 따로 출력
#
#   확인: 슬라이싱 뒤에도 원본 개수는 6건 그대로

# events = ["09:05 CAM01 정상", "09:18 CAM03 위험",
#           "09:25 CAM02 정상", "09:30 CAM01 PPE미착용",
#           "09:45 CAM04 정상", "10:00 CAM02 위험구역"]
# first_3 = events[:3]
# recent_5 = events[-5:]
# reversed_e = events[::-1]

# print("처음 3건:", first_3)
# print("최근 5건:")
# for e in recent_5:
#     print(" ", e)
# print("가장 최근:", reversed_e[0])
# print("원본 개수:", len(events))

# 슬라이드 11. 실습 - append·pop으로 이벤트 큐 만들기
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 빈 큐에 이벤트 2건을 끝에 차례로 추가
#   ② "[긴급] 화재감지"는 맨 앞(0번)에 끼워 넣기
#   ③ 다른 카메라 이벤트 2건 묶음을 한 번에 이어 붙이기
#   ④ "대기 ○건: [...]" 출력
#   ⑤ 맨 앞 이벤트를 꺼내 "처리: ○" 출력 후 "남은 ○건"
#
#   확인: 처리되는 것은 [긴급] 화재감지, 남은 건수는 4건

# queue = []
# queue.append("09:05 CAM01 정상")
# queue.append("09:15 CAM03 위험")

# # (2) 긴급 이벤트는 맨 앞에
# queue.insert(0, "[긴급] 화재감지")

# # (3) 다른 카메라 묶음 합치기
# queue.extend(["09:40 CAM05 정상", "09:42 CAM06 정상"])
# print(f"대기 {len(queue)}건:", queue)

# # (4) 앞에서부터 꺼내 처리
# first = queue.pop(0)
# print("처리:", first)
# print(f"남은 {len(queue)}건")

import json
with open("data/config.json", "r", encoding="utf-8") as f:
    config = json.load(f)
print("현장:", config["site"])

# (1) 구역별 이름·위험도·카메라 수
for zone, info in config["zones"].items():
    print(f"{zone} {info['name']} 위험도 {info['risk']} 카메라 {len(info['cameras'])}대")

# (2) 위험도 "상" 구역의 카메라 모으기
cams = []
for zone, info in config["zones"].items():
    if info["risk"] == "상":
        cams = cams + info["cameras"]
print("상 구역 카메라:", cams)

# (3) 이벤트 신뢰도를 구역 기준과 비교
events = [("A구역", 0.78), ("B구역", 0.78), ("D구역", 0.90), ("E구역", 0.95)]
for zone, conf in events:
    info = config["zones"].get(zone)
    if info is None:
        print(f"{zone}: 설정 없음")
    elif conf >= info["min_confidence"]:
        print(f"{zone} {conf}: 경보")
    else:
        print(f"{zone} {conf}: 보류 (기준 {info['min_confidence']})")

# (4) 알림 받을 사람
print("알림:", ", ".join(config["alert"]["notify"]))