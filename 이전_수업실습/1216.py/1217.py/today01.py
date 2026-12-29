#h색의 종류 - 빨강, 주황, 노랑, 파랑(0~179)
#s채도 - 색의 진하기- 0에 가까우면 흰색, 회색, 검정 같은 무채색(0~255)
#v명도 - 밝기, 낮과 밤의 차이가 주로 여기에 나타남(0~255)
# 장점 - 색의 종류와 밝기가 나뉘어 있어 범위를 정하기 쉬움

# 1. 같은 조끼를 낮과 밤에 비교하기(bgr은 세 값이 변함, hsv는 v만 변함)
# import cv2

# for name in ["day", "night"]:
#     img = cv2.imread(f"data/cctv_{name}.png")
#     hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

#     bgr_vest = img[120:170, 60:80]
#     hsv_vest = hsv[120:170, 60:80]
#     print(name) #day night
#     print("  B G R 평균:",bgr_vest.mean(axis=(0,1)).round()) 
#     print("  H S V 평균:",hsv_vest.mean(axis=(0,1)).round()) #v명도만 변함
# print("HSV 배열:",hsv.shape,hsv.dtype) #(240, 640, 3) uint8

# 2. inRange()로 색 마스크 만들기(무슨 화면이 나옴)
# import numpy as np 
# import cv2 

# img = cv2.imread("data/cctv_day.png")
# hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

# lower = np.array([5, 120, 120])
# upper = np.array([20, 255, 255])
# mask = cv2.inRange(hsv, lower, upper)

# print(mask.shape,mask.dtype,np.unique(mask))
# print("조끼 픽셀", hsv[140,70],"=>",mask[140,70])
# print("바닥 픽셀", hsv[220,100],"=>",mask[220,100])
# print("노란 선", hsv[101,100],"=>",mask[101,100])

# cv2.imshow("mask",mask)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

#3. 찾은 색만 남기고 개수 세기
#bitwise_and()로 그 색만 남기고 countNonZero()로 픽셀 수를 센다
# import numpy as np 
# import cv2 

# img = cv2.imread("data/cctv_day.png")
# hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))

# only =cv2.bitwise_and(img, img, mask=mask)
# print("조끼 픽셀:", only[140,70], "/ 바닥 픽셀", only[220, 100])

# count = cv2.countNonZero(mask)
# print("찾은 픽셀:", count,"개")
# print("화면 비율:",round(count/mask.size*100,2),"%")

# cv2.imwrite("data/cctv_day_only.png", only) #조끼만 남은 화면
# cv2.imwrite("data/cctv_day_mask.png", mask) #조끼만 남은 화면의 마스크

# 4. 범위를 바꾸면 결과가 달라진다.
# 좁으면 조끼를 놓치고(미탐) 넓으면 노란 선까지 잡힌다(오탐)
# import numpy as np 
# import cv2 

# tests = {"좁게": ([13, 225, 240],[13, 255, 255]),
#          "알맞게": ([5, 120, 120],[20, 255, 255]),
#          "H  넓게": ([5, 120, 120],[30, 255, 255]),
#          "S,V 낮게": ([5, 50, 50],[30, 255, 255])}

# img = cv2.imread("data/cctv_day.png")
# hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
# for name, (low, high) in tests.items():
#     mask = cv2.inRange(hsv, np.array(low), np.array(high))
#     vest = cv2.countNonZero(mask[120:170, 60:80])
#     vest += cv2.countNonZero(mask[160:195, 190:206])
#     total = cv2.countNonZero(mask)
#     print(f"{name}: 조끼 {vest}/1560, 조끼 밖 {total - vest}")