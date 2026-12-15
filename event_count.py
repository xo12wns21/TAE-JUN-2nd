# events = [
#     ("09:05", "CAM01", "정상", 25),
#     ("09:15", "CAM03", "위험", 78),
#     ("09:40", "CAM01", "PPE미착용", 60),
#     ("10:20", "CAM01", "위험", 82),
#     ("10:45", "CAM02", "정상", 30),
#     ("11:10", "CAM03", "위험", 91),
# ]

# cam_count = {}
# hour_count = {}
# matrix = {}
# top = {}

# for t, cam, kind, score in events:
#     cam_count[cam] = cam_count.get(cam, 0) + 1

#     hour = t[:2] + "시"
#     hour_count[hour] = hour_count.get(hour, 0) + 1

#     if cam not in matrix:
#         matrix[cam] = {}
#     matrix[cam][kind] = matrix[cam].get(kind, 0) + 1

#     if score > top.get(cam, 0):
#         top[cam] = score

# print(f"카메라별: {cam_count}")
# print(f"시간대별: {hour_count}")
# for cam, kinds in matrix.items():
#     print(f"{cam}: {kinds}")
# print(f"카메라별 최고 점수: {top}")
