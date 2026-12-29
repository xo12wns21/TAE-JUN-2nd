LOG = "data/control_log.txt"


def parse_line(line):
    parts = line.strip().split()
    return {
        "발생시각": parts[0] + " " + parts[1],
        "수준": parts[2],
        "위치": parts[3],
        "유형": parts[4],
        "신뢰도": float(parts[5]),
    }


def parse_file(path):
    events = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip() or line.startswith("#"):
                continue
            try:
                events.append(parse_line(line))
            except (ValueError, IndexError):
                pass
    return events


def filter_events(events, zone=None, min_conf=0.0, level="WARN"):
    picked = []
    for event in events:
        if event["수준"] != level:
            continue
        if zone is not None and event["위치"] != zone:
            continue
        if event["신뢰도"] < min_conf:
            continue
        picked.append(event)
    return picked


events = parse_file(LOG)
warns = filter_events(events)
zone_a = filter_events(events, zone="A구역")
high = filter_events(events, min_conf=0.9)
errors = filter_events(events, level="ERROR")
print(f"확인: WARN {len(warns)} / A구역 {len(zone_a)} / 신뢰도 0.9 이상 {len(high)}건 / ERROR {len(errors)}")
