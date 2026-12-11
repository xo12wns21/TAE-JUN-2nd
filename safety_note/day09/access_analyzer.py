import csv, json, os
from datetime import datetime

def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_access(path):
    with open(path, "r", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def to_time(hhmm):
    return datetime.strptime("2026-12-03 " + hhmm, "%Y-%m-%d %H:%M")

def check_entry(row, workers):
    """입장 한 건의 위반 유형 리스트"""
    info = workers.get(row["사번"])
    if info is None:
        return ["미등록"]
    found = []
    if row["구역"] not in info["허가구역"]:
        found.append("미허가구역")
    if not info["안전교육"]:
        found.append("교육미이수")
    if row["헬멧"] != "Y" or row["조끼"] != "Y":
        found.append("PPE미착용")
    return found

def check_stays(rows, config):
    """체류초과·퇴장누락 위반 리스트 (시각, 사번, 구역, 유형)"""
    inside, found = {}, []
    for r in rows:
        key = (r["사번"], r["구역"])
        if r["방향"] == "IN":
            inside[key] = r["시각"]
        elif key in inside:
            t_in = inside.pop(key)
            minutes = (to_time(r["시각"]) - to_time(t_in)).total_seconds() / 60
            if minutes > config["zones"][r["구역"]]["max_stay_min"]:
                found.append((t_in, r["사번"], r["구역"], "체류초과"))
    for key, t_in in inside.items():
        found.append((t_in, key[0], key[1], "퇴장누락"))
    return found

def analyze(rows, workers, config):
    found = []
    for r in rows:
        if r["방향"] == "IN":
            for kind in check_entry(r, workers):
                found.append((r["시각"], r["사번"], r["구역"], kind))
    found = found + check_stays(rows, config)
    result = []
    for t, wid, zone, kind in sorted(found):
        name = workers.get(wid, {}).get("이름", "미등록자")
        result.append({"시각": t, "사번": wid, "이름": name, "구역": zone, "유형": kind})
    return result

def count_by(items, key):
    counts = {}
    for it in items:
        counts[it[key]] = counts.get(it[key], 0) + 1
    return counts

def make_report(rows, violations):
    by_kind = count_by(violations, "유형")
    by_name = count_by(violations, "이름")
    top_kind = sorted(by_kind.items(), key=lambda kv: kv[1], reverse=True)[0]
    top_zone = sorted(count_by([v for v in violations if v["유형"] == top_kind[0]], "구역").items(),
                      key=lambda kv: kv[1], reverse=True)[0][0]
    repeat = [n for n, c in by_name.items() if c >= 3]
    entries = len([r for r in rows if r["방향"] == "IN"])
    lines = [f"오늘 입장 {entries}건에서 위반 {len(violations)}건이 확인되었습니다. (입장 대비 위반 비율 {0 if entries == 0 else len(violations) / entries * 100:.0f}%)",
             f"가장 많은 위반은 {top_kind[0]}({top_kind[1]}건)이며 {top_zone}에서 가장 많았습니다.",
             f"위반 3건 이상 작업자({', '.join(repeat)})는 면담과 교육이 필요합니다."]
    return {"date": "2026-12-03", "입장": entries, "위반": len(violations),
            "유형별": by_kind, "작업자별": by_name, "구역별": count_by(violations, "구역"),
            "보고": lines, "상세": violations}

# ===== [10일차 추가] 기능 [B] 시간대별 위반 건수 =====
# 시그니처: count_by_hour(violations) → {시: 건수}. peak_hour → (시, 건수) 또는 (None, 0)
# 입력: analyze가 만든 목록. 쓰는 칸은 "시각"뿐이고 값은 "08:10"처럼 시:분이다.
# 외부 라이브러리: 이 두 함수는 표준 연산만 쓴다.
# 핵심 로직: 앞 두 글자를 정수 시로 세고, 건수가 가장 큰 시를 고른다.
# 예외: 위반이 없으면 빈 dict와 (None, 0). 빈 dict에 max를 쓰면 오류가 난다.

def count_by_hour(violations):
    counts = {}  # 시 → 건수. 문자 "10"과 "9"로 정렬하면 10이 9보다 앞에 온다.
    for v in violations:  # 위반 한 건씩 본다.
        hour = int(v["시각"][:2])  # "10:30"의 앞 두 글자만 취해야 10시다. 한 글자면 1이 된다.
        counts[hour] = counts.get(hour, 0) + 1  # 처음 보는 시는 0에서 1로 시작한다.
    return dict(sorted(counts.items()))  # 정수라 8, 9, 10 순서가 된다.

def peak_hour(violations):
    counts = count_by_hour(violations)  # 시별 건수를 먼저 만든다.
    if not counts:  # 위반이 한 건도 없으면 최다 시를 고를 수 없다.
        return None, 0
    hour = max(counts, key=counts.get)  # 이름 순이 아니라 건수가 가장 큰 시를 고른다.
    return hour, counts[hour]  # 시와 그 건수를 같이 돌려준다.

# ===== [10일차 추가 끝] =====

workers = load_json("data/workers.json")
config = load_json("data/config.json")
rows = load_access("data/access_log.csv")
violations = analyze(rows, workers, config)
report = make_report(rows, violations)
by_hour = count_by_hour(violations)  # 위반 시각을 시 단위로 묶는다.
top_hour, top_n = peak_hour(violations)  # 가장 많은 시. 없으면 (None, 0).
report["시간대별"] = by_hour  # 리포트에 시별 건수를 남긴다.
report["최다시간"] = {"시": top_hour, "건수": top_n}
if top_hour is None:
    report["보고"].append("시간대별 위반은 없습니다.")
else:
    report["보고"].append(f"시간대별로는 {top_hour}시가 {top_n}건으로 가장 많습니다.")

folder = os.path.join("safety_note", "day09")
os.makedirs(folder, exist_ok=True)
with open(os.path.join(folder, "access_report_20261203.json"), "w", encoding="utf-8") as f:
    json.dump(report, f, ensure_ascii=False, indent=2)

print("유형별:", report["유형별"])
print("작업자별:", report["작업자별"])
print("구역별:", report["구역별"])
for v in violations[:5]:
    print(" ", v["시각"], v["이름"], v["구역"], v["유형"])
print("  ... 총", len(violations), "건")
print("[관리자 보고]")
for line in report["보고"]:
    print(" ", line)
print("시간대별:", by_hour)

_sample = [{"시각": "08:10"}, {"시각": "08:55"}, {"시각": "09:25"},
           {"시각": "10:30"}, {"시각": "10:31"}, {"시각": "10:59"}]
assert count_by_hour(_sample) == {8: 2, 9: 1, 10: 3}, "정상: 8시 2, 9시 1, 10시 3"
assert peak_hour(_sample) == (10, 3), "정상: 최다는 10시 3건"
assert count_by_hour([{"시각": "09:00"}, {"시각": "10:00"}, {"시각": "10:59"}]) == {9: 1, 10: 2}, "경계: 10시가 9시 뒤에 온다"
assert peak_hour([]) == (None, 0), "엣지: 위반이 없으면 (None, 0)"
print("테스트 4개 통과")
