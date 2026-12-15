import json, os
LOG = "data/control_log.txt"


def parse_line(line):
    parts = line.strip().split()
    return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],
            "유형": parts[4], "신뢰도": float(parts[5])}


def parse_file(path):
    events = []
    bad = 0
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            try:
                events.append(parse_line(line))
            except (ValueError, IndexError):
                bad += 1
    return events, bad


def count_by(events, key):
    counts = {}
    for e in events:
        k = e[key]
        counts[k] = counts.get(k, 0) + 1
    return counts


def summarize(events, bad):
    warns = [e for e in events if e["수준"] == "WARN"]
    confs = [e["신뢰도"] for e in warns]
    errors = []
    for e in events:
        if e["수준"] == "ERROR":
            hhmm = e["발생시각"].split()[1][:5]
            errors.append(f"{hhmm} {e['위치']}")
    return {
        "처리": len(events),
        "깨진줄": bad,"WARN": len(warns),"구역별": count_by(warns, "위치"),"유형별": count_by(warns, "유형"),"평균신뢰도": round(sum(confs) / len(confs), 2),"장비오류": errors,
    }


events, bad = parse_file(LOG)
summary = summarize(events, bad)

os.makedirs("reports", exist_ok=True)
with open("reports/log_summary_20261203.json", "w", encoding="utf-8") as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)

errors = json.dumps(summary["장비오류"], ensure_ascii=False)
print(f'"처리": {summary["처리"]}, "깨진줄": {summary["깨진줄"]}, "WARN": {summary["WARN"]},')
print(f'"평균신뢰도": {summary["평균신뢰도"]}, "장비오류": {errors}')
