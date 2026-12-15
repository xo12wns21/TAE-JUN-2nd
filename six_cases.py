# 6가지 현장 상황마다 자료구조 고르기

# # 1.
# events = [
#     ("09:00", "CAM01", "정상"),
# ]
# events.append(("09:15", "CAM02", "위험"))
# events.append(("09:30", "CAM01", "위험"))
# print(f"이벤트 {len(events)}건, 마지막 {events}[-1][0]")

# # 2.
# workers = {"W001": "김안전", "W002": "이작업"}
# print(f"WOO2 = {workers['W002']}")

# # 3.
# cameras = {"CAM01": (120, 80),"CAM02": (300, 150)}
# print(f"CAM02 위치 x={cameras['CAM02'][0]}, y={cameras['CAM02'][1]}")

# # 4.
# on_cams = {"CAM01", "CAM02"}
# print(f"CAM03 켜짐? {'CAM03' in on_cams}")

# # 5.
# danger = {}
# for time, cam, status in events:
#     if status == "위험":
#         danger[cam] = danger.get(cam, 0) + 1
# print(f"카메라별 위험: {danger}")

# # 6.
# morning = {"김안전", "이작업"}
# afternoon = {"이작업", "박관리"}
# print(f"종일 근무: {morning & afternoon}")