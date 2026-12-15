# 요청했던 것 : 위반 목록에서 시(hour)별 건수 {8: 2, 9: 1, ...}를 시 오름차순으로,
#              가장 많은 시와 건수를 (시, 건수)로, 위반이 없으면 (None, 0)


def count_by_hour(violations):
    counts = {}  # 시(정수) → 건수. 문자 "10"과 "9"를 정렬하면 10이 9보다 앞에 온다.
    for v in violations:
        # hour = v["시각"][:1]  # 틀림: "08:10"은 "0", "10:30"은 "1"이 된다. 10시가 1시로 묶인다.
        hour = int(v["시각"][:2])  # "08:10"의 앞 두 글자 08을 정수 8로. 10시는 10이다.
        counts[hour] = counts.get(hour, 0) + 1
    return dict(sorted(counts.items()))  # 정수 키라 8, 9, 10 순서로 정렬된다.


def peak_hour(violations):
    counts = count_by_hour(violations)
    # hour = max(counts, key=counts.get)  # 틀림: 위반이 없으면 빈 dict라 오류가 난다.
    if not counts:
        return None, 0  # 정답: 위반이 없으면 (None, 0)
    hour = max(counts, key=counts.get)  # 건수가 가장 큰 시를 고른다.
    return hour, counts[hour]


sample = [{"시각": "08:10"}, {"시각": "08:55"}, {"시각": "09:25"},
          {"시각": "10:30"}, {"시각": "10:31"}, {"시각": "10:59"}]
boundary = [{"시각": "09:00"}, {"시각": "10:00"}, {"시각": "10:59"}]

assert count_by_hour(sample) == {8: 2, 9: 1, 10: 3}, "정상: 8시 2건, 9시 1건, 10시 3건"
assert peak_hour(sample) == (10, 3), "정상: 가장 많은 시는 10시 3건"
assert count_by_hour(boundary) == {9: 1, 10: 2}, "경계: 9시와 10시는 숫자 오름차순. 10:00은 10시다"
assert peak_hour([]) == (None, 0), "엣지: 위반이 없으면 (None, 0)"

print("테스트 4개 통과")
print(count_by_hour(sample), peak_hour(sample))
