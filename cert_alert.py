# ■ 문제  작업자 교육·자격 이수 기록으로 만료·임박을 판정해 화면에 출력하고,
#         조치가 필요한 것만 CSV와 게시용 알림문으로 저장하는 도구를 AI와 함께 만들어라.
# ■ 데이터  data/certs.csv : 사번, 이름, 교육명, 이수일(YYYY-MM-DD), 유효일수
# ■ 규칙  만료일 = 이수일 + 유효일수 / 오늘 = 2026-12-11
#         남은 일수 < 0 → 만료, 0~30 → 임박, 나머지 → 정상
# ■ 순서  ① prompt_cert.md 5요소 채우기 → ② 의사코드 받고 검토 → ③ 코드 받기
#         ④ 아래에 붙여 넣고 줄마다 내 말로 주석 → ⑤ 출력 예와 비교

import csv  # 표로 된 이수 기록을 칸 이름과 함께 읽으려고 가져온다
import os  # 알림 폴더가 없으면 만들려고 가져온다
from datetime import datetime, timedelta  # 이수일 계산과 오늘 날짜 비교에 쓴다

TODAY = datetime.strptime("2026-12-11", "%Y-%m-%d").date()  # 과제에서 오늘을 이 날짜로 고정한다
CERTS = "data/certs.csv"  # 이수 기록 위치
ALERT_CSV = "alerts/cert_alerts.csv"  # 만료·임박만 저장하는 표
NOTICE = "alerts/notice_20261211.txt"  # 게시판에 붙일 문장


def judge_status(remain):
    if remain < 0:  # 만료일이 오늘보다 앞이면 이미 끝났다
        return "만료"
    if remain <= 30:  # 0일과 30일도 곧 끝나므로 임박이다. 31일부터 정상이다
        return "임박"
    return "정상"  # 한 달보다 더 남았다


def load_certs(path):
    with open(path, "r", encoding="utf-8") as f:  # 한글 이름과 교육명이 깨지지 않게 연다
        return list(csv.DictReader(f))  # 한 줄이 교육 한 건이다. 같은 사람 두 줄은 따로 둔다


def build_checks(records, today):
    checked = []  # 만료일과 남은 일수를 붙인 결과
    for row in records:  # 교육 한 건씩 판정한다. 사람 단위로 합치지 않는다
        done = datetime.strptime(row["이수일"], "%Y-%m-%d").date()  # 이수일을 날짜로 바꾼다
        expire = done + timedelta(days=int(row["유효일수"]))  # 만료일 = 이수일 + 유효일수
        remain = (expire - today).days  # 오늘을 빼면 남은 일수. 지났으면 음수다
        checked.append({
            "사번": row["사번"],
            "이름": row["이름"],
            "교육명": row["교육명"],
            "만료일": expire.isoformat(),  # 화면과 CSV에 2026-11-18처럼 쓴다
            "남은일수": remain,
            "상태": judge_status(remain),
        })
    checked.sort(key=lambda item: item["남은일수"])  # 가장 많이 지난 교육이 맨 위다
    return checked


def count_status(checked):
    counts = {"만료": 0, "임박": 0, "정상": 0}  # 없는 상태도 0으로 보이게 미리 만든다
    for item in checked:
        counts[item["상태"]] += 1  # 교육 한 건을 그 상태 칸에 더한다
    return counts


def need_action(checked):
    return [item for item in checked if item["상태"] != "정상"]  # 저장과 알림은 만료·임박만


def notice_line(item):
    who = f"{item['이름']}({item['사번']}) {item['교육명']}"  # 게시문에서 사람과 교육을 구분한다
    if item["남은일수"] < 0:  # 지난 일수는 음수이므로 부호를 떼고 '지남'으로 쓴다
        return f"- {who} : {-item['남은일수']}일 지남 → 해당 작업 투입 금지"
    return f"- {who} : {item['남은일수']}일 남음 → 만료 전 갱신"  # 0~30일은 아직 유효하지만 갱신이 필요하다


def save_alerts(action):
    os.makedirs("alerts", exist_ok=True)  # 폴더가 없어도 저장이 되게 한다
    with open(ALERT_CSV, "w", encoding="utf-8", newline="") as f:  # 윈도우에서 빈 줄이 끼지 않게 newline을 비운다
        writer = csv.DictWriter(f, fieldnames=["사번", "이름", "교육명", "만료일", "남은일수", "상태"])
        writer.writeheader()  # 나중에 표를 열었을 때 칸 이름이 보이게 한다
        writer.writerows(action)  # 만료·임박 9건만 쓴다
    lines = ["[교육·자격 만료 알림] 2026-12-11 기준"]  # 게시문 제목
    for item in action:  # 남은 일수가 적은 순서를 게시문에도 유지한다
        lines.append(notice_line(item))
    with open(NOTICE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")  # 마지막에 줄바꿈을 넣어 파일이 깔끔하게 끝나게 한다


def show(checked, counts, action):
    for item in checked:  # 정상까지 포함해 남은 일수 순으로 화면에 찍는다
        print(f"{item['상태']} {item['이름']} {item['교육명']} 만료일 {item['만료일']} 남은 {item['남은일수']} 일")
    print("상태별:", counts)
    print(f"저장: {ALERT_CSV} {len(action)} 건 / {NOTICE}")
    print("[교육·자격 만료 알림] 2026-12-11 기준")
    for item in action:
        print(" ", notice_line(item))
    expired = [item["이름"] for item in checked if item["상태"] == "만료"]  # 관리자에게 말할 만료 교육의 이름
    print(f"보고: 만료 {len(expired)}건({', '.join(expired)})은 해당 작업 투입을 즉시 막고 재이수 전까지 출입을 제한한다.")


checked = build_checks(load_certs(CERTS), TODAY)  # 12개 교육을 각각 판정한다
counts = count_status(checked)
action = need_action(checked)  # 정상을 빼면 9건이 남는다
save_alerts(action)
show(checked, counts, action)
