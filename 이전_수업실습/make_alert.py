# 요구사항 : 신뢰도 0.7 이상만 알림, fire·smoke = critical / 나머지 warning,
#           표준 라이브러리만, timestamp는 ISO 형식, 필수 키가 없으면 None

# --- 틀린 코드 5곳 ---
# 1) import pandas as pd
# def make_alert(d: dict):
#     3) if d["confidence"] > 0.7:          # 0.7 이상을 버린다. 0.699도 알림이 된다.
#         return None
#     4) levels = {"fire": "critical"}      # smoke가 warning이 된다.
#     return {"message": f"{d['label']} 감지 ({d['confidence'] * 100:.0f}%)",
#             "level": levels.get(d["label"], "warning"),
#             2) "timestamp": datetime.now().isoformat(timespec="seconds")}
#             # datetime을 import하지 않아 NameError
#     5) label, confidence 키가 없으면 위 줄에서 KeyError. None이어야 한다.

from datetime import datetime


def make_alert(d: dict):
    if "label" not in d or "confidence" not in d:
        return None
    if d["confidence"] < 0.7:
        return None
    levels = {"fire": "critical", "smoke": "critical"}
    return {"message": f"{d['label']} 감지 ({d['confidence'] * 100:.0f}%)",
            "level": levels.get(d["label"], "warning"),
            "timestamp": datetime.now().isoformat(timespec="seconds")}


tests = [{"label": "fire", "confidence": 0.7}, {"label": "fire", "confidence": 0.699},
         {"label": "smoke", "confidence": 0.9}, {"label": "person", "confidence": 0.95},
         {"confidence": 0.9}]

for d in tests:
    print(d, "->", make_alert(d))
