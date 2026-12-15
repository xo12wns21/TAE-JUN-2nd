THRESHOLD = 70

def calc_risk(base, violations, factor=1.0):
    return (base + violations * 10) * factor

def get_grade(score):
    if score >= 90:
        return "매우위험"
    elif score >= THRESHOLD:
        return "위험"
    elif score >= 50:
        return "주의"
    return "정상"

def format_line(name, score):
    return f"{name}: {score:.0f}점 ({get_grade(score)})"

if __name__ == "__main__":
    print("safety_utils 자체 테스트")
    print(get_grade(95), get_grade(75), get_grade(30))

# import - 표준 라이브러리, pip - 외부 라이브러리
# pip install opencv-python - 외부 라이브러리 설치
# pip list - 설치된 외부 라이브러리 목록 확인
# pip freeze > requirements.txt - 설치된 외부 라이브러리 목록 파일 생성
# pip install -r requirements.txt - 설치된 외부 라이브러리 목록 파일 설치
# import cv2 - 설치한 패키지를 모듈처럼 사용

# 예외와 try/except - 예외 처리
# text = "abc"
# try:
#     score = int(text)
#     print("점수:", score)
# except ValueError:
#     print("숫자가 아닙니다.", text)

# try:
#     avg = 100 / 0
# except ZeroDivisionError:
#     avg = 0
# else:
#     print("나눗셈 성공") #에러가 없을 때만
# finally:
#     print("평균 :", avg) #항상 실행

# (1) 문자열 → 정수, 실패하면 None
# def to_int(text):
#     try:
#         return int(text)
#     except ValueError:
#         return None

# print(to_int("85"), to_int("8 5"), to_int(""))

# # (2) 평균 : 빈 리스트면 0
# def safe_average(scores):
#     try:
#         return sum(scores) / len(scores)
#     except ZeroDivisionError:
#         return 0

# print(safe_average([70, 80]), safe_average([]))

# # (3) 작업자 조회 : 없는 ID면 "미등록"
# workers = {"W001": "김안전", "W002": "이작업"}
# def find_worker(wid):
#     try:
#         return workers[wid]
#     except KeyError:
#         return "미등록"

# print(find_worker("W001"), find_worker("W009"))

# # (4) 여러 값 변환 : 성공·실패 개수
# raw = ["85", "abc", "42", "", "91"]
# ok, fail = 0, 0
# for r in raw:
#     try:
#         int(r)
#         ok += 1
#     except ValueError:
#         fail += 1
# print(f"성공 {ok}건, 실패 {fail}건")

# 파일로 기록하는 이유 (휘발성 메모리(전원끄면 사라짐), 비휘발성 메모리, 상대경로)

# open과 mode(r[기존 내용 읽기 read],w[지우고 새로 쓰기 write],a[끝에 이어 쓰기 append],encoding="utf-8"[한글 약속표])

# import os
# os.makedirs("notes", exist_ok=True)

# with open("notes/check.txt", "w", encoding="utf-8") as f:
#     f.write("09:00 a구역 통로 확인\n")
#     f.write("09:30 b구역 누유 발견\n")
# 1. 줄바꿈이 되지 않으므로 \n을 추가, 2. 문자열만 가능 int

# with open("notes/check.txt", "a", encoding="utf-8") as f:
#     f.write("10:00 c구역 이상 없음\n")

# with open("notes/check.txt", "r", encoding="utf-8") as f:
#     lines = f.readlines()
# print(len(lines), "줄")
# for line in lines:
#     print(line.strip())

# import os
# os.makedirs("notes", exist_ok=True)
# PATH = "notes/check.txt"

# # (1) 새 파일로 시작 (제목 한 줄)
# with open(PATH, "w", encoding="utf-8") as f:
#     f.write("작업 전 점검 메모\n")

# # (2) 메모 3줄 이어 쓰기
# memos = ["보호구 착용 확인", "비상구 통로 확보", "B구역 누유 발견"]
# with open(PATH, "a", encoding="utf-8") as f:
#     for m in memos:
#         f.write(m + "\n")

# # (3) 다시 읽어 번호 붙여 출력 (첫 줄은 제목)
# with open(PATH, "r", encoding="utf-8") as f:
#     lines = f.readlines()
# print(lines[0].strip())
# num = 1
# for line in lines[1:]:
#     print(f"  {num}. {line.strip()}")
#     num += 1

# # (4) "누유"가 들어간 줄만 찾기
# for line in lines:
#     if "누유" in line:
#         print("확인 필요:", line.strip())

# import os
# os.makedirs("notes", exist_ok=True)

# # (1) 한글을 cp949로 저장
# with open("notes/cp949_memo.txt", "w", encoding="cp949") as f:
#     f.write("A구역 헬멧 미착용\n")

# # (2) utf-8로 읽으면? → 에러를 잡아 이유 출력
# try:
#     with open("notes/cp949_memo.txt", "r", encoding="utf-8") as f:
#         print(f.read())
# except UnicodeDecodeError:
#     print("utf-8로는 못 읽음 → 저장한 약속표(cp949)와 다르다")

# # (3) 저장한 약속표로 읽어 utf-8로 다시 저장 (통일)
# with open("notes/cp949_memo.txt", "r", encoding="cp949") as f:
#     text = f.read()
# with open("notes/utf8_memo.txt", "w", encoding="utf-8") as f:
#     f.write(text)
# print("utf-8로 변환 저장:", text.strip())

# # (4) 없는 파일이면 빈 리스트
# def read_lines(path):
#     try:
#         with open(path, "r", encoding="utf-8") as f:
#             return f.readlines()
#     except FileNotFoundError:
#         return []

# print(len(read_lines("notes/utf8_memo.txt")), len(read_lines("notes/none.txt")))

# import csv, os
# os.makedirs("events", exist_ok=True)
# PATH = "events/zone_check.csv"

# # (1) 헤더 + 3행 저장
# rows = [["구역", "점검자", "점수"],
#         ["A구역", "김안전", "78"],
#         ["B구역", "이작업", "92"],
#         ["C구역", "박관리", "65"]]
# with open(PATH, "w", encoding="utf-8", newline="") as f:
#     writer = csv.writer(f)
#     writer.writerows(rows)

# # (2) 한 행 이어 쓰기 (a 모드 + writerow)
# with open(PATH, "a", encoding="utf-8", newline="") as f:
#     writer = csv.writer(f)
#     writer.writerow(["D구역", "최관리", "88"])

# # (3) 읽어서 70점 이상만 (점수는 문자열로 읽힌다)
# with open(PATH, "r", encoding="utf-8") as f:
#     reader = csv.reader(f)
#     header = next(reader)
#     for row in reader:
#         if int(row[2]) >= 70:
#             print(f"{row[0]} {row[1]} {row[2]}점")

import csv, os
os.makedirs("events", exist_ok=True)
PATH = "events/standard.csv"
FIELDS = ["발생시각", "위치", "유형", "심각도", "신뢰도", "스냅샷경로"]
events = [
    {"발생시각": "2026-12-03 09:05", "위치": "A구역", "유형": "헬멧미착용", "심각도": "상", "신뢰도": 0.92, "스냅샷경로": "snap_001.jpg"},
    {"발생시각": "2026-12-03 09:40", "위치": "B구역", "유형": "지게차근접", "심각도": "상", "신뢰도": 0.88, "스냅샷경로": "snap_002.jpg"},
    {"발생시각": "2026-12-03 10:15", "위치": "A구역", "유형": "통로점유", "심각도": "하", "신뢰도": 0.75, "스냅샷경로": "snap_003.jpg"},
    {"발생시각": "2026-12-03 11:02", "위치": "C구역", "유형": "조끼미착용", "심각도": "중", "신뢰도": 0.81, "스냅샷경로": "snap_004.jpg"},
    {"발생시각": "2026-12-03 11:30", "위치": "A구역", "유형": "끼임위험접근", "심각도": "상", "신뢰도": 0.95, "스냅샷경로": "snap_005.jpg"},
]

# (1) DictWriter로 저장
with open(PATH, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(events)

# (2) DictReader로 읽어 전체 출력. 파일을 닫기 전에 리스트로 받는다
with open(PATH, "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
for r in rows:
    print(r["발생시각"][11:], r["위치"], r["유형"], r["심각도"])

# (3) 심각도 "상"만 / 위치별 건수
high = [r["유형"] for r in rows if r["심각도"] == "상"]
print("상 등급:", high)
counts = {}
for r in rows:
    counts[r["위치"]] = counts.get(r["위치"], 0) + 1
print("위치별:", counts)

# (4) 신뢰도는 문자열로 읽힌다 → float로 바꿔 평균
avg = sum([float(r["신뢰도"]) for r in rows]) / len(rows)
print(f"평균 신뢰도: {avg:.2f}")


import random
from datetime import datetime, timedelta

random.seed(2026)
ZONES = ["A구역", "B구역", "C구역"]
TYPES = ["헬멧미착용", "조끼미착용", "위험구역침범", "정상"]
FIELDS = ["발생시각", "위치", "유형", "점수"]
start = datetime(2026, 12, 3, 9, 0)


def make_event(t):
    kind = random.choice(TYPES)
    if kind == "정상":
        score = random.randint(0, 40)
    else:
        score = random.randint(50, 100)
    zone = random.choice(ZONES)
    return {
        "발생시각": t.strftime("%Y-%m-%d %H:%M"),
        "위치": zone,
        "유형": kind,
        "점수": score,
    }


def generate(n, start):
    events = []
    t = start
    for _ in range(n):
        t = t + timedelta(minutes=random.randint(3, 20))
        events.append(make_event(t))
    return events


sim_events = generate(10, start)
sim_path = os.path.join("events", "sim_" + start.strftime("%Y%m%d") + ".csv")
os.makedirs("events", exist_ok=True)
with open(sim_path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(sim_events)

with open(sim_path, "r", encoding="utf-8") as f:
    sim_rows = list(csv.DictReader(f))

print(f"{len(sim_rows)}건 저장 → {sim_path.replace(os.sep, '/')}")
for r in sim_rows[:3]:
    print(f"  {r['발생시각']} {r['위치']} {r['유형']} {r['점수']}")
print(f"마지막 이벤트: {sim_rows[-1]['발생시각']}")