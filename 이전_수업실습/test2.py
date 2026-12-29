
# # #split(쪼개기)
# # #a = "http://www.naver.com"
# # #print(a.split(".")) - split(쪼개기) ['http://www', 'naver', 'com']
# # #print(a[0,1,2]) - 0일 떄: http://www, 2일 때: naver, 3일 때: com

# # #replace(변환)
# # #text = "CAM01 위험감지 / CAM02 위험감지"
# # #print(text.replace("위험감지", "안전확인")) - replace 사용법

# # #join
# # #print("안녕하세요".join([a]))


# # # 로그 한 줄 문자열을 split으로 분해하기

# # # STEP 1. 로그 한 줄을 쉼표로 자르기

# # log = "2026-04-30 09:15:23,CAM01,위험감지,78,김안전"

# # # STEP 4에서는 위 줄만 아래로 바꿔서 다시 실행 (코드는 그대로)

# # # log = "2026-04-30 10:02:11,CAM02,PPE미착용,65,이작업"

# # parts = log.split(",")              # 쉼표 기준으로 자르기

# # print("=" * 30)

# # print("STEP 1. split 결과")

# # print(parts)

# # print(f"조각 수: {len(parts)}")     # 조각 개수 → 5

# # # STEP 2. 조각을 이름 있는 변수에 담기

# # timestamp = parts[0]             # 2026-04-30 09:15:23

# # camera = parts[1]                # CAM01

# # event_type = parts[2]            # 위험감지

# # score = int(parts[3])              # 78 (계산에 쓸 거니까 숫자로)

# # worker_name = parts[4]           # 김안전

# # print("=" * 30)

# # print("STEP 2. 필드 분리")

# # print(f"시각: {timestamp}")

# # print(f"카메라: {camera}")

# # print(f"이벤트: {event_type}")

# # print(f"점수: {score} (자료형: {type(score)})")

# # print(f"작업자: {worker_name}")

# # print(f"점수 + 10 = {score + 10}")

# # # STEP 3. 두 번 자르기 - 날짜·시간 → 연월일·시분초

# # dt = timestamp.split(" ")          # 띄어쓰기 기준 → ['2026-04-30', '09:15:23']

# # date = dt[0]

# # time = dt[1]

# # ymd = date.split("-")              # 하이픈 기준 → ['2026', '04', '30']

# # hms = time.split(":")              # 콜론 기준 → ['09', '15', '23']

# # print("=" * 30)

# # print("STEP 3. 날짜·시간 분해")

# # print(f"날짜: {date} / 시간: {time}")

# # print(f"연: {ymd[0]}, 월: {ymd[1]}, 일: {ymd[2]}")

# # print(f"시: {hms[0]}, 분: {hms[1]}, 초: {hms[2]}")

# # # 슬라이싱 방식과 비교 (결과가 같아야 함)

# # print(f"슬라이싱으로 연도: {timestamp[:4]} / split으로 연도: {ymd[0]}")

# # # 정리 문장 (f-string으로 다시 합치기)

# # print("=" * 30)

# # print(f"[{ymd[1]}월 {ymd[2]}일 {hms[0]}:{hms[1]}] "

# #       f"{camera}에서 {worker_name} 작업자 {event_type} (점수 {score})")   # 카메라, 작업자, 이벤트

# # print("=" * 30)

# # # STEP 4. 맨 위 log를 두 번째 로그로 바꾸고 다시 실행해 보세요.

# # #         코드를 한 글자도 안 고쳐도 결과가 바뀌는지 확인!


# # in(있는 지만 알면 됨), find(어디에 있는 지 알아야 함) log.find("CAM01"), count(몇 번 있는 지 알아야 함) text.count("안전")

# #log = "2026-12-02 CAM01 위험감지 점수 78 / CAM01 위험감지"
# #print("위험" in log) - ture
# #print("안전" in log) - false
# #print(log.find("CAM01")) - 11 가장 먼저 나오는 시작점
# #print(log.find("화재")) - -1 없으면 이렇게 나옴
# #print(log.count("CAM01")) - 2
# #print(log.count("화재")) - 0 없으니까


# # 문자열 검색 - in / find / count

# log = "[09:15:23] CAM01 위험감지 점수78 / CAM02 정상 / CAM01 위험감지"

# # 1. in - 있는지 없는지 (True / False)

# print("위험" in log)            # True

# print("화재" in log)            # False

# print("화재" not in log)       # True  ← '없는지' 확인

# # 2. find - 어디에 있는지 (위치 번호)

# print(log.find("CAM01"))          # 11

# print(log.find("화재"))            # 결과를 예상해 보세요: -1

# # find 결과로 슬라이싱

# pos = log.find("CAM02")

# print(log[pos: ])                 # CAM02 정상 / CAM01 위험감지

# print(log[pos:pos + 5])        # CAM02  (5글자)

# # 3. count - 몇 번 나오는지

# print(log.count("CAM01"))          # 2

# print(log.count("정상"))           # 결과를 예상해 보세요: 1

# print(log.count("화재"))           # 결과를 예상해 보세요: 0

# print(log.count("위험"))           # 결과를 예상해 보세요: 2  (왜 그럴까? : log에서 위험이라는 단어는 2번이 있기 때문입니다.)

# # 4. 대소문자 구분

# status = "WARN: helmet off"

# print("warn" in status)                 # 결과를 예상해 보세요: false

# print("warn" in status.lower())          # True  ← 소문자로 맞춘 뒤 검색


# import json, os
# LOG = "data/control_log.txt"


# def parse_line(line):
#     parts = line.strip().split()
#     return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],
#             "유형": parts[4], "신뢰도": float(parts[5])}


# def parse_file(path):
#     events = []
#     bad = 0
#     with open(path, "r", encoding="utf-8") as f:
#         for line in f:
#             if not line.strip() or line.startswith("#"):
#                 continue
#             try:
#                 events.append(parse_line(line))
#             except (ValueError, IndexError):
#                 bad += 1
#     return events, bad


# def count_by(events, key):
#     counts = {}
#     for e in events:
#         k = e[key]
#         counts[k] = counts.get(k, 0) + 1
#     return counts


# def summarize(events, bad):
#     warns = [e for e in events if e["수준"] == "WARN"]
#     errors = [f"{e['발생시각'].split()[1][:5]} {e['위치']}"
#               for e in events if e["수준"] == "ERROR"]
#     avg = sum(e["신뢰도"] for e in warns) / len(warns)
#     return {"date": "2026-12-03",
#             "처리": len(events),
#             "깨진줄": bad, "WARN": len(warns),
#             "구역별": count_by(warns, "위치"),
#             "유형별": count_by(warns, "유형"),
#             "평균신뢰도": round(avg, 2),
#             "장비오류": errors,
#             }


# events, bad = parse_file(LOG)
# summary = summarize(events, bad)

# os.makedirs("reports", exist_ok=True)
# with open("reports/log_summary_20261203.json", "w", encoding="utf-8") as f:
#     json.dump(summary, f, ensure_ascii=False, indent=2)

# print(json.dumps(summary, ensure_ascii=False, indent=2))

# import numpy as np
# import matplotlib.pyplot as plt

# img = np.array([[0,  0,   0,   0,  0],
#                 [0, 25, 255, 255,  0],
#                 [0, 255, 128, 255, 0],
#                 [0, 255, 255, 255, 0],
#                 [0, 0, 0, 0, 0]], dtype=np.uint8)

# print(img)
# print("크기:",img.shape)
# plt.imshow(img, cmap="gray")
# plt.show()

# import numpy as np

# score = [78, 92, 65, 85]
# arr = np.array(score)
# print(arr) # [78 92 65 85]
# print(score) # [78, 92, 65, 85]
# print(type(arr)) # numpy.ndarray

# zone_week = np.array([[3, 1, 4, 2, 0],
#                       [2, 2, 1, 5, 3],
#                       [0, 1, 0, 1, 2]])
# print(zone_week) # [[3 1 4 2 0] [2 2 1 5 3] [0 1 0 1 2]]

# mixed = np.array([1, 2.5, 3])
# print(mixed) # 정수와 실수가 있으면 실수로 통일
# print(np.array([1, "2"])) #숫자와 문자가 있으면 문자로 통일

# import numpy as np  # 이미지 크기 배열을 만들기 위해 numpy를 불러온다
# import matplotlib.pyplot as plt  # 그림을 확인하고 PNG로 저장하기 위해 pyplot을 불러온다


# def make_black_canvas():
#     # 조건 ①: 빛이 없는 검정 화면을 세로 60, 가로 80으로 만든다
#     return np.zeros((60, 80), dtype=np.uint8)  # uint8이라 픽셀 값이 0~255 안에 고정된다


# def make_gray_canvas():
#     # 조건 ②: 검정 캔버스와 같은 크기의 회색 화면을 만든다
#     return np.full((60, 80), 128, dtype=np.uint8)  # 모든 칸을 128로 채워 중간 밝기로 맞춘다


# def make_brightness_steps():
#     # 조건 ③: 0부터 32씩 뛰는 8단계를 한 줄로 만든다
#     levels = np.arange(0, 256, 32)  # 256 미만까지만 포함되어 8개(0~224)가 된다
#     # 2행 4열로 접고 uint8로 바꿔 확인용 계단 배열을 맞춘다
#     return levels.reshape(2, 4).astype(np.uint8)


# def make_cctv_floor():
#     # 조건 ④: seed를 42로 고정해 실행할 때마다 같은 바닥이 나오게 한다
#     np.random.seed(42)
#     # 80 이상 121 미만 정수를 60x80으로 뽑아 가짜 CCTV 바닥을 만든다
#     floor = np.random.randint(80, 121, size=(60, 80))
#     return floor.astype(np.uint8)  # 픽셀 저장 형식인 uint8로 맞춘다


# def describe_canvas(name, canvas):
#     # 조건 ⑤: 이름, 모양, 자료형, 최소, 최대를 예시와 같은 순서로 출력한다
#     print(name, canvas.shape, canvas.dtype, int(canvas.min()), int(canvas.max()))


# def show_canvas(canvas):
#     # 배열마다 새 창을 열어 이전 그림이 덮이지 않게 한다
#     plt.figure()
#     # 0은 검정, 255는 흰색으로 고정해 배열 값 그대로 밝기를 본다
#     plt.imshow(canvas, cmap="gray", vmin=0, vmax=255)
#     # 창을 닫기 전에도 다음 저장이 이어지게 해서 중간에 끊겨도 파일이 남게 한다
#     plt.show(block=False)


# def save_canvas(file_name, canvas):
#     # 조건 ⑥: 화면에서 본 것과 같은 밝기 기준으로 PNG에 저장한다
#     plt.imsave(file_name, canvas, cmap="gray", vmin=0, vmax=255)


# def run_canvas_practice():
#     # 네 배열을 이름과 함께 리스트에 모아 for문으로 같은 순서로 처리한다
#     canvases = [
#         ("검정", make_black_canvas()),
#         ("회색", make_gray_canvas()),
#         ("계단", make_brightness_steps()),
#         ("CCTV", make_cctv_floor()),
#     ]
#     for name, canvas in canvases:  # 출력, 확인, 저장을 배열마다 반복한다
#         describe_canvas(name, canvas)
#         if name == "계단":  # 확인 조건의 2행 4열 값을 그대로 보여 준다
#             print(canvas)
#         show_canvas(canvas)
#         file_name = f"canvas_{name}.png"  # canvas_검정.png 같은 이름으로 맞춘다
#         save_canvas(file_name, canvas)
#         print(f"저장 완료: {file_name}")


# run_canvas_practice()  # 네 장을 만들고 확인한 뒤 PNG로 저장한다
# plt.show()  # 네 그림 창을 닫기 전까지 화면을 유지한다

# import numpy as np  # 시간 칸을 자르고 합·평균·피크를 구하려고 넘파이를 불러온다

# # 0번 칸은 0시, 23번 칸은 23시라 칸 번호가 곧 시각이다
# hourly = np.array([0, 0, 0, 0, 0, 1, 2, 6, 9, 5, 3, 2,
#                    1, 4, 5, 3, 2, 1, 1, 0, 0, 0, 0, 0])


# def print_day_summary(counts):
#     # 24칸을 더해야 하루 합계가 나온다
#     total = int(counts.sum())
#     # 평균은 45/24라 1.875이고, 둘째 자리에서 1.88이 된다
#     average = round(float(counts.mean()), 2)
#     # 가장 큰 값이 들어 있는 칸 번호가 피크 시각이다
#     peak_hour = int(counts.argmax())
#     # 배열[i]로 그 시각의 건수를 꺼낸다
#     peak_count = int(counts[peak_hour])
#     # max·min으로 그 건수가 하루에서 가장 많은지 확인한다
#     if peak_count == int(counts.max()) and peak_count > int(counts.min()):
#         # 합계, 평균, 피크를 출력 예와 같은 한 줄로 맞춘다
#         print(f"합계 {total}건, 평균 {average:.2f}건, 피크 {peak_hour}시 {peak_count}건")
#     return total  # 업무시간 비율을 낼 때 하루 합계를 다시 쓴다


# def print_work_hours(counts, total):
#     # 8시~17시는 끝 시각이 포함되므로 18시 앞에서 자른다
#     work = counts[8:18]
#     # 업무시간 칸만 더하면 35가 된다
#     work_sum = int(work.sum())
#     # 35/45를 백분율로 반올림하면 78이다
#     ratio = round(work_sum / total * 100)
#     # 구간 배열과 합, 하루 대비 비율을 한 줄로 낸다
#     print(f"업무시간: {work} 합 {work_sum}건 ({ratio}%)")


# def print_am_pm(counts):
#     # 오전 8~11시는 12시 전이라 끝 인덱스를 12로 둔다
#     morning = int(counts[8:12].sum())
#     # 오후 13~17시는 18시 전이라 끝 인덱스를 18로 둔다
#     afternoon = int(counts[13:18].sum())
#     # 둘 중 합이 큰 쪽을 문장으로 고른다
#     if morning > afternoon:
#         # 오전이 더 크면 예시 문장 그대로 찍는다
#         print(f"오전 {morning}건 > 오후 {afternoon}건 → 오전이 더 많다")
#     elif afternoon > morning:
#         # 오후가 더 크면 비교 방향을 바꿔 찍는다
#         print(f"오후 {afternoon}건 > 오전 {morning}건 → 오후가 더 많다")
#     else:
#         # 같으면 부등호 대신 같다는 문장을 찍는다
#         print(f"오전 {morning}건 = 오후 {afternoon}건 → 같다")


# def print_commute(counts):
#     # 출근 직전 5·6·7시는 8시 전 세 칸이다
#     before = counts[5:8]
#     # 퇴근 후는 18시부터 배열 끝까지다
#     after_sum = int(counts[18:].sum())
#     # 출근 전 배열과 퇴근 후 합을 한 줄로 낸다
#     print(f"출근 전: {before} / 퇴근 후 합: {after_sum}")


# def print_edge_slices(counts):
#     # 음수 시작 -4는 끝에서 네 번째인 20시다
#     last4 = counts[-4:]
#     # 배열[-1]은 23시라 마지막 4시간의 끝 칸과 같다
#     if int(counts[-1]) == int(last4[-1]):
#         # 끝 네 칸을 출력 예 형식으로 찍는다
#         print(f"마지막 4시간: {last4}")
#     # step 2는 0시, 2시처럼 짝수 시각만 고른다
#     even_hours = counts[::2]
#     # 짝수 시각 배열을 한 줄로 찍는다
#     print(f"짝수 시각: {even_hours}")
#     # step -1로 뒤집고 앞 3칸을 취하면 23·22·21시다
#     head3 = counts[::-1][:3]
#     # 뒤집은 배열의 앞 3개를 찍는다
#     print(f"뒤집어 앞 3개: {head3}")


# def show_hourly_report(counts):
#     # ① 합계, 평균, 피크를 먼저 내고 하루 합계를 받아 온다
#     total = print_day_summary(counts)
#     # ② 업무시간 구간과 하루 대비 비율
#     print_work_hours(counts, total)
#     # ③ 오전과 오후 중 더 많은 쪽
#     print_am_pm(counts)
#     # ④ 출근 직전과 퇴근 후
#     print_commute(counts)
#     # ⑤ 마지막 4시간, 짝수 시각, 뒤집은 앞 3개
#     print_edge_slices(counts)


# show_hourly_report(hourly)  # 1~5번을 출력 예와 같은 순서로 찍는다

# import numpy as np  # 시간 칸을 자르고 복사하려고 넘파이를 불러온다


# def make_hourly():
#     # 0번 칸은 0시이고, 0~5시에는 센서 오류 기록이 섞여 있다
#     return np.array([2, 1, 3, 0, 1, 1, 2, 6, 9, 5, 3, 2,
#                      1, 4, 5, 3, 2, 1, 1, 0, 0, 0, 0, 0])


# def add_counts(counts):
#     # 합계는 칸을 하나씩 더해야 원본 52와 보고 44가 나온다
#     total = 0
#     # 24칸을 차례로 봐야 하루 전체를 더할 수 있다
#     for value in counts:
#         # 넘파이 칸을 정수로 바꿔 누적한다
#         total = total + int(value)
#     # 비교 출력에 쓸 하루 합계를 돌려준다
#     return total


# def try_slice_view():
#     # ①은 복사 없이 잘라서 고친 값이 원본에도 가는지 본다
#     hourly = make_hourly()
#     # 7시부터 9시까지는 10시 앞에서 끊어야 세 칸이 된다
#     rush = hourly[7:10]
#     # 첫 칸이 7시라, 뷰이면 원본 7시도 같이 0이 된다
#     rush[0] = 0
#     # 원본 7시가 0이면 슬라이스가 원본을 건드린 것이다
#     print("view 실험 → 원본 7시:", int(hourly[7]))


# def try_slice_copy():
#     # ②는 ①에서 바뀐 기록을 버리고 원본을 다시 만든다
#     hourly = make_hourly()
#     # copy로 자르면 고친 칸이 원본과 분리된다
#     rush = hourly[7:10].copy()
#     # 복제본의 7시만 0으로 지운다
#     rush[0] = 0
#     # 원본 7시가 6이면 복사가 원본을 지킨 것이다
#     print("copy 실험 → 원본 7시:", int(hourly[7]))
#     # 이 깨끗한 원본을 ③의 바탕으로 넘긴다
#     return hourly


# def clear_night(hourly):
#     # 보고용은 원본과 칸을 공유하면 지울 때 기록도 사라진다
#     report = hourly.copy()
#     # 0시 오류 기록은 보고용에서만 지운다
#     report[0] = 0
#     # 1시 오류 기록도 보고용에서만 지운다
#     report[1] = 0
#     # 2시 오류 기록도 보고용에서만 지운다
#     report[2] = 0
#     # 3시도 야간 구간이라 보고용에서는 0으로 맞춘다
#     report[3] = 0
#     # 4시 오류 기록을 보고용에서 지운다
#     report[4] = 0
#     # 5시까지 지우면 0~5시가 모두 0이 된다
#     report[5] = 0
#     # 원본은 그대로 두고 지운 배열만 돌려준다
#     return report


# def print_report_compare(hourly):
#     # ③ 원본은 남기고 야간만 0인 보고용 배열을 만든다
#     report = clear_night(hourly)
#     # ④ 원본의 0~5시와 하루 합계를 찍는다
#     print("원본 0~5시:", hourly[0:6], "합계", add_counts(hourly))
#     # 보고용은 야간 8이 빠져 합계가 44가 된다
#     print("보고 0~5시:", report[0:6], "합계", add_counts(report))


# def run_slice_check():
#     # ① 뷰 실험을 먼저 출력한다
#     try_slice_view()
#     # ②가 돌려준 깨끗한 원본으로 ③과 ④를 잇는다
#     hourly = try_slice_copy()
#     # 원본과 보고용의 0~5시, 합계를 나란히 출력한다
#     print_report_compare(hourly)


# run_slice_check()  # 1~4번을 출력 예와 같은 순서로 찍는다

# import numpy as np
# import matplotlib.pyplot as plt

# frame = np.full((8, 10), 100, dtype=np.uint8) #회색
# frame[2:5, 3:7] = 255 # 흰색
# roi = frame[1:6, 2:8] # 흰색 부분
# print(roi.shape) # (5, 6)
# print(roi) # [[255 255 25   5 255 255 255] [255 255 255 255 255 255] [255 255 255 255 255 255] [255 255 255 255 255 255] [255 255 255 255 255 255]]

# print(frame[::-1].shape, frame[:,::-1].shape) # (8, 10) (10, 8)
# print(frame[::2,::2].shape) # (4, 5) 2칸씩 건너뛰면서 가져온다

# plt.imshow(frame, cmap="gray", vmin=0, vmax=255)
# plt.show() # 회색 부분과 흰색 부분이 있는 그림을 보여준다 