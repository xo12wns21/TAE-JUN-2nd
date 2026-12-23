# 슬라이드 9. 실습 - 구역 안내 HTML 만들기 (학생용)
#
# ■ 문제  구역 설정 파일을 읽어 제목, 사진, 구역 표가 있는 HTML 파일을 만들고 브라우저로 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - json.load, 딕셔너리 items, for문
#   - f-문자열, 문자열 더하기, 파일 쓰기
#   - h1, img, table, tr, th, td
#
# ■ 할 일
#   ① zone_config.json에서 구역 이름과 좌표(x1, y1, x2, y2) 읽기
#   ② 제목과 작업장 사진이 들어간 HTML 글자 만들기
#   ③ 구역마다 표 한 줄(이름, 왼쪽 위, 오른쪽 아래, 크기) 추가
#   ④ zone_page.html로 저장하고 여는 태그와 닫는 태그의 수 비교
#   ⑤ 파일을 브라우저로 열어 사진과 표가 보이는지 확인
#
# ■ 출력 예
#   위험구역 (180, 130) (310, 225) 130x95
#   통로 (0, 103) (170, 205) 170x102
#   h1 여는 태그 1 / 닫는 태그 1
#   tr 여는 태그 3 / 닫는 태그 3
#   td 여는 태그 8 / 닫는 태그 8
#   사진: 1 개 / 저장: zone_page.html
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import json

# 주어진 데이터 (구역 설정 파일)
with open("data/zone_config.json", encoding="utf-8") as f:
    config = json.load(f)

# ② 제목과 작업장 사진
html = "<!DOCTYPE html>\n<html lang='ko'>\n<head>\n"
html += "<meta charset='UTF-8'>\n<title>구역 안내</title>\n</head>\n<body>\n"
html += "<h1>작업장 구역 안내</h1>\n"
html += f"<img src='{config['camera']}' alt='작업장 사진' width='480'>\n"

# ③ 구역 표
html += "<table border='1'>\n"
html += "<tr><th>이름</th><th>왼쪽 위</th><th>오른쪽 아래</th><th>크기</th></tr>\n"
for name, box in config["zones"].items():
    x1, y1, x2, y2 = box
    size = f"{x2 - x1}x{y2 - y1}"
    html += f"<tr><td>{name}</td><td>({x1}, {y1})</td><td>({x2}, {y2})</td><td>{size}</td></tr>\n"
    print(name, (x1, y1), (x2, y2), size)
html += "</table>\n</body>\n</html>\n"

# ④ 저장하고 태그 수 비교
with open("zone_page.html", "w", encoding="utf-8") as f:
    f.write(html)

for tag in ["h1", "tr", "td"]:
    print(f"{tag} 여는 태그 {html.count(f'<{tag}>')} / 닫는 태그 {html.count(f'</{tag}>')}")
print("사진:", html.count("<img"), "개 / 저장: zone_page.html")
