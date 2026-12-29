# 12/07 월요일 수업 정리

# 딕셔너리 = dict{"키": "값","키2": "값2","키3": "값3"} - 이게 기본 구조
# 
# dict{name:"홍길동", age:20, city:"서울"} - {키}, :값 사용, 키는 중복 불가
# print(a["name"])

# worker = {"name": "홍길동", "age": 20, "city": "서울"}
# print(worker["name"])
# print(worker["age"])

# d = {(0, 0): "원점"}
# print(d[(0, 0)])

# worker = {"id": "W2026045", "name": "김안전", "team": "안전팀", "score": 78}

# # (2) 키로 꺼내기
# print(f"ID: {worker['id']}, 이름: {worker['name']}")
# print(f"팀: {worker['team']}, 점수: {worker['score']}점")

# # (3) 값으로 리스트도 넣을 수 있다
# worker["ppe"] = ["helmet", "vest"]
# print(f"보호구 {len(worker['ppe'])}개: {worker['ppe']}")

# # (4) 튜플을 키로 : 좌표 → 위험도
# risk_map = {(50, 100): "중간", (200, 300): "높음"}
# print(risk_map[(200, 300)])

# d[key] = value - 딕셔너리[키] = 값 키 없으면 추가, 있으면 수정
# del d[key] - 딕셔너리[키] 삭제(변환 없음), d.pop(key) - 출력, d.pop(key) - 없으면 None출력, 없으면 default 반환
# d.update(other) - 딕셔너리 한번에 추가/수정, d.clear() - 딕셔너리 초기화

# worker = {"name": "김안전", "score": 78}
# worker["team"] = "안전팀"
# worker["seore"] = 85
# print(worker)

# worker.update({"score": 90, "grage": "a"})
# print(worker)

# del worker["seore"]
# print(worker)

# worker = {"id": "W2026045", "name": "김안전", "score": 78, "temp_pass": "T-0412"}

# # (1) 추가와 수정 : 같은 문법, 키가 있느냐 없느냐의 차이
# worker["team"] = "안전팀"        # 추가
# worker["score"] = 85              # 수정
# print(worker)

# # (2) 여러 항목을 한 번에
# worker.update({"grade": "A", "zone": "B구역"})
# print(worker)

# # (3) 만료된 임시출입증 삭제 : 값도 돌려받기
# expired = worker.pop("temp_pass")
# print(f"만료 처리: {expired}")

# # (4) 없을 수도 있는 키 안전 삭제
# token = worker.pop("token", None)
# print(f"token: {token}")
# print(worker)

# in연산자(존재 확인), get메서드(키,기본값)으로 안전 접근
# counts[cam] = counts.get(cam, 0(0번부터 시작해서)) + 1

# worker = {"name": "김안전", "score": 78}
# print("name" in worker)
# print(78 in worker.values())

# print(worker.get("age", 0)) 
# print(worker.get("name", "미등록")) - 있으면 김안전, 없으면 미등록

# counts = {}
# for cam in ["cam1", "cam3", "cam1"]:
#     counts[cam] = counts.get(cam, 0) + 1
# print(counts)

# worker = {"name": "김안전", "score": 78}

# # (1) 없는 키는 기본값으로
# print(f"연락처: {worker.get('phone', "미등록")}")
# print(f"점수: {worker.get('score', 0)}")

# # (2) 카메라별 이벤트 수 : 카운터 패턴
# events = ["CAM01", "CAM03", "CAM01", "CAM02", "CAM01"]
# counts = {}
# for cam in events:
#     counts[cam] = counts.get(cam, 0) + 1
# print(counts)

# # (3) 작업자별 점수 합계와 횟수 → 평균
# records = [("김안전", 78), ("이작업", 92), ("김안전", 84)]
# total, cnt = {}, {}
# for name, s in records:
#     total[name] = total.get(name, 0) + s
#     cnt[name] = cnt.get(name, 0) + 1
# print(f"김안전 평균 {total['김안전'] / cnt['김안전']:.1f}")

# keys, values, items 메서드

# # score = {"김안전": 78, "이작업": 92, "박관리": 84}
# # print(list(score.keys()))
# # print(list(score.values()))
# # print(list(score.items()))
# sum() - 합, max() - 최대값, min() - 최소값, len() - 길이


# events = [("CAM01", "김안전", 30),
#           ("CAM03", "이작업", 65),
#           ("CAM01", "박관리", 78),
#           ("CAM02", "김안전", 82)]

# # (1) 카메라별 이벤트 수
# cam_counts = {}
# for cam, name, score in events:
#     cam_counts[cam] = cam_counts.get(cam, 0) + 1

# # (2) items()로 출력
# for cam, cnt in cam_counts.items():
#     print(f"{cam}: {cnt}건")

# # (3) keys / values
# print("카메라 목록:", list(cam_counts.keys()))
# print(f"총: {sum(cam_counts.values())}건")


# for k in d, for k in d.keys() 키만
# for v in d.values() 값만(합계, 평균에 활용)
# for k, v in d.items() 키와 값 모두(가장 자주 씀)

# scores = {"김안전": 78, "이작업": 92, "박관리": 84}
# for name in scores.keys(): #scores로만 작성해도 됨
#     print(name) # 김안전, 이작업, 박관리

# for score in scores.values():
#     print(score) # 78, 92, 84

# for name, score in scores.items():
#     print(f"{name}: {score}") # 김안전: 78, 이작업: 92, 박관리: 84


# workers = {
#     "W001": {"name": "김안전", "score": 78},
#     "W002": {"name": "이작업", "score": 92},
#     "W003": {"name": "박관리", "score": 85},
# }

# # (1) 바깥은 items()로, 안쪽은 키로
# for wid, info in workers.items():
#     print(f"{wid} {info['name']}: {info['score']}점")

# # (2) 80점 이상만
# for wid, info in workers.items():
#     if info['score'] >= 80:
#         print(f"  우수: {info['name']}")

# # (3) 평균 : 점수만 모은 리스트
# scores = [info["score"] for info in workers.values()]
# print(f"평균 {sum(scores) / len(scores):.1f}점")

# 딕셔너리{} 리스트[] - 키값은 다 동일하게 !!
# event = [
#     ("CAM01", "김안전", 30), # 0번째 인덱스
#     ("CAM03", "이작업", 65), # 1번째 인덱스
#     ("CAM01", "박관리", 78), # 2번째 인덱스
#     ("CAM02", "김안전", 82), # 3번째 인덱스
# ]

# print(event[0][0]) # CAM01
# print(event[0][1]) # 김안전
# print(event[0][2]) # 30

# workers = {
#     "W001": {"name": "김안전", "zone": "A구역", "time": "09:00",
#              "ppe": {"helmet": True, "vest": True}},
#     "W002": {"name": "이작업", "zone": "B구역", "time": "09:10",
#              "ppe": {"helmet": True, "vest": False}},
#     "W003": {"name": "박관리", "zone": "B구역", "time": "09:20",
#              "ppe": {"helmet": False, "vest": False}},
# }

# # (1) 3단계 접근
# print(workers["W002"]["ppe"]["vest"])        # False

# # (2) 미착용자 이름과 위치
# for wid, info in workers.items():
#     if not (info["ppe"]["helmet"] and info["ppe"]["vest"]):
#         print(f"✗ {info['name']} ({info['zone']} {info['time']})")

# # (3) 현장 조치 후 갱신 : 이작업이 조끼를 착용
# workers["W002"]["ppe"]["vest"] = True

# # (4) 완전 착용 인원
# complete = 0
# for info in workers.values():
#     if info["ppe"]["helmet"] and info["ppe"]["vest"]:
#         complete += 1
# print(f"완전 착용 {complete}/{len(workers)}명")

# # zip + 컴프리헨션
# names = ["김안전", "이작업"]
# scores = [78, 85]
# result = {n:s for n, s in zip(names, scores)}
# print(result) # {'김안전': 78, '이작업': 85}

# boosted = {n:s + 5 for n,s in result.items()}
# high = {n:s for n,s in result.items() if s >= 80}
# print(high) # {'이작업': 85}
# flipped = {s:n for n,s in result.items()} # 값 키 바꾸기
# print(flipped) # {78: '김안전', 85: '이작업'}

# names = ["김안전", "이작업", "박관리", "정안전"]
# scores = [78, 85, 65, 92]

# # (1) 두 리스트 → 딕셔너리
# name_score = {n: s for n, s in zip(names, scores)}
# print(name_score)

# # (2) 변환 : 모두 +5
# bonus = {n: s + 5 for n, s in name_score.items()}
# print(bonus)

# # (3) 고르기 : 80점 이상
# high = {n: s for n, s in name_score.items() if s >= 80}
# print(high)

# # (4) 뒤집기 : 점수 → 이름
# by_score = {s: n for n, s in name_score.items()}
# print(by_score[92])


# add, remove로 추가, 삭제
# 집합 - set {1, 2, 2, 3} - {1, 2, 3} - 중복 불가, 순서 없음
# cams = {"cam1", "cam2", "cam1"}  - 중괄호 = set 사용 가능 
# empty = set()
# cams.add("cam5") - 추가
# print(cams)

# m = {"김안전", "이작업", "박관리"}
# a = {"박관리", "정안전", "최작업"}

# all_workers = print(m | a )#합집합
# both = print(m & a )#교집합
# only_m = print(m - a )#차집합

# log = ["CAM01", "CAM03", "CAM01", "CAM02", "CAM03"]
# cams = set(log) # []를 {}로 바꿈
# print(f"카메라 {len(cams)}대: {sorted(cams)}")

# # (2) 오전·오후 작업자
# morning = {"김안전", "이작업", "박관리"}
# afternoon = {"박관리", "정안전", "최작업"}
# print("오늘 전원:", sorted(morning | afternoon))
# print("종일 근무:", morning & afternoon)
# print("오전만:", sorted(morning - afternoon))

# # (3) 빠진 보호구
# required = {"helmet", "vest", "shoes"}
# worn = {"helmet"}
# print("미착용:", sorted(required - worn)) #sorted() - 순서대로 나오게 하는 것

