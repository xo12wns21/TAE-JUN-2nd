# 카메라: (프레임별 감지 O=착용 X=미착용, 이벤트 목록)
cams = {
    "CAM01": ("OOOXOOXXXOOOOXXOOOOO",
              [{"type": "PPE미착용"}, {"type": "정상"}, {"type": "PPE미착용"}]),
    "CAM03": ("XXXXOOOOOOXXXOOOOOOO",
              [{"type": "위험구역침범"}, {"type": "PPE미착용"}]),
}


# ① X 프레임 수
def count_violations(detections):
    violations = 0
    for mark in detections:
        if mark == "X":
            violations += 1
    return violations


# ② X가 n번 연속된 순간의 프레임 번호 (1부터, 한 구간에서 한 번)
def find_alert_frames(detections, n=3):
    alerts = []
    streak = 0
    for i, mark in enumerate(detections):
        frame = i + 1
        if mark == "X":
            streak += 1
            if streak == n:
                alerts.append(frame)
        else:
            streak = 0
    return alerts


# ③ 이벤트에서 key 값별 건수
def count_by(events, key):
    counts = {}
    for event in events:
        value = event[key]
        counts[value] = counts.get(value, 0) + 1
    return counts


# ④ 요약 3줄. 계산은 ①~③에 맡긴다
def summarize(name, detections, events):
    total = len(detections)
    violations = count_violations(detections)
    rate = violations / total * 100
    alerts = find_alert_frames(detections)
    by_type = count_by(events, "type")
    return [
        f"[{name}] 위반 {violations}/{total}프레임 ({rate:.0f}%)",
        f"  연속 알림 프레임: {alerts}",
        f"  유형별: {by_type}",
    ]


for name, (detections, events) in cams.items():
    for line in summarize(name, detections, events):
        print(line)
    print(f"{name} 2연속 기준: {find_alert_frames(detections, 2)}")
