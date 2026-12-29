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
                # bad += 1  # 틀림: 빈 줄과 # 주석까지 세면 깨진줄이 7이 된다. 정답은 이 줄을 세지 않는 것, 깨진줄 3.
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
        "깨진줄": bad,
        "WARN": len(warns),
        "구역별": count_by(warns, "위치"),
        # "유형별": count_by(warns, "위치"),  # 틀림: 구역 이름이 나온다. 정답은 키 "유형", 헬멧미착용 5.
        "유형별": count_by(warns, "유형"),
        # "평균신뢰도": round(sum(confs) / len(events), 2),  # 틀림: 26으로 나누면 0.49. 정답은 WARN 15건으로 나누면 0.85.
        "평균신뢰도": round(sum(confs) / len(confs), 2),
        "장비오류": errors,
    }


events, bad = parse_file(LOG)
summary = summarize(events, bad)
print(json.dumps({"처리": summary["처리"], "깨진줄": summary["깨진줄"], "WARN": summary["WARN"],
                  "유형별": summary["유형별"], "평균신뢰도": summary["평균신뢰도"]},
                 ensure_ascii=False))
