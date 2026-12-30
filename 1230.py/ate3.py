# 종합 실습 ③. 월간 관제 기록 점검
# 목표: 11월 경보 기록으로 오탐 비율, 조치 완료율, 늦은 조치와 미조치를 계산하고 반기 점검에 올릴 보고를 쓴다
import os
import sys
import pandas as pd
import plotly.express as px
sys.dont_write_bytecode = True  # data 폴더에 __pycache__를 새로 만들지 않는다
sys.path.insert(0, "data")  # daily_report.py가 data 폴더에 있어서 경로를 알려 준다 (safety 폴더에서 실행)
import daily_report
from daily_report import add_section
daily_report.AUTHOR = "박태준"  # 원본 파일은 고치지 않고 작성자만 여기서 정한다

# 주어진 데이터: 읽기만 하고 CSV에 다시 저장하지 않는다
df = pd.read_csv("data/alerts_nov.csv", encoding="utf-8-sig", parse_dates=["발생시각", "조치완료시각"])
FOLDER = os.path.join("safety_note", "day22")  # 결과를 저장할 폴더

# ① 판정별 건수
counts = df["판정"].value_counts().to_dict()
print("판정별:", counts)

# ② 오탐 비율 = 오탐 / (실제 위험 + 오탐) × 100 (판단 보류·미확인은 분모에 넣지 않고 따로 센다)
real_n = counts.get("실제 위험", 0)  # 그 판정이 한 건도 없으면 0
false_n = counts.get("오탐", 0)
etc_n = counts.get("판단 보류", 0) + counts.get("미확인", 0)
if real_n + false_n == 0:
    false_rate = "산출 불가"
else:
    false_rate = f"{false_n / (real_n + false_n) * 100:.1f}%"
print("오탐 비율:", false_rate, "/ 판단 보류·미확인", etc_n, "건은 따로")

# ③ 실제 위험 조치 완료율 = 조치 완료 / 실제 위험 × 100
real = df[df["판정"] == "실제 위험"]
todo = real[real["조치완료시각"].isna()]  # 미조치 = 실제 위험인데 조치완료시각이 빈 칸
done_n = real_n - len(todo)
if real_n == 0:
    done_rate = "산출 불가"
else:
    done_rate = f"{done_n / real_n * 100:.1f}%"
print("조치 완료율:", done_rate, f"({done_n}/{real_n})")

# ④ 조치가 24시간을 넘긴 경보와 미조치 경보 (미조치는 걸린 시간이 빈 칸이라 24시간 초과에 들어가지 않는다)
seconds = (real["조치완료시각"] - real["발생시각"]).dt.total_seconds()
late = real[seconds > 24 * 60 * 60]
print("24시간 초과:", list(late["경보ID"]), "/ 미조치:", list(todo["경보ID"]))

# ⑤ 구역별 실제 위험 수와 미조치 수
zone = real.groupby("구역").size().reset_index(name="실제 위험")
zone["미조치"] = [list(todo["구역"]).count(name) for name in zone["구역"]]  # 미조치가 없는 구역은 0
print(zone.to_string(index=False))

# ⑥ 구역 × 판정 건수를 CSV로 저장한다 (utf-8-sig: 엑셀에서 한글이 깨지지 않는다)
audit = df.groupby(["구역", "판정"]).size().reset_index(name="건수")
audit.to_csv(os.path.join(FOLDER, "alert_audit.csv"), index=False, encoding="utf-8-sig")

# ⑦ 관리자 보고 세 줄 (비율 두 개, 고칠 곳)
worst = ", ".join(zone[zone["미조치"] == max(zone["미조치"])]["구역"])  # 미조치가 가장 많은 구역
print("[관리자 보고]")
print(f"  11월 경보 {len(df)}건, 오탐 비율 {false_rate}, 실제 위험 조치 완료율 {done_rate}.")
print(f"  미조치가 가장 많은 구역은 {worst} - 조치 담당과 연락 경로를 점검한다.")
print("  미조치·지연 기록은 그대로 남으므로 이번 달 안에 조치하고 결과를 기록한다.")

# ⑧ 결과를 그려 저장하고, 문서 3절에 확정으로 넣는다
fig = px.bar(audit, x="구역", y="건수", color="판정", barmode="group", text="건수",
             category_orders={"판정": ["실제 위험", "오탐", "판단 보류", "미확인"]},  # 막대와 범례 순서
             color_discrete_map={"실제 위험": "#E03131", "오탐": "#ADB5BD", "판단 보류": "#FAB005", "미확인": "#868E96"},
             labels={"구역": "", "건수": "건수 (건)"},  # 축 제목
             title=f"11월 구역별 경보 판정 - 오탐 {false_rate}, 조치 완료율 {done_rate}",
             width=950, height=450)
fig.write_html(os.path.join(FOLDER, "c3_alert_audit.html"))  # 브라우저로 여는 파일

opinion = "미조치 3건(A-1108·A-1115·A-1124)을 가장 먼저 조치하고, 미조치가 2건으로 가장 많은 C동 지게차 통로는 조치 담당과 연락 경로를 점검하며, 오탐이 실제 위험보다 많은 B동 적재구역은 경보 설정을 확인해야 한다."  # 내 판단 한 문장
add_section(3, "확정", fig=fig, opinion=opinion)