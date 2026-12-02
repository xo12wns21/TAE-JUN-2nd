#문자열 인덱싱
# 문자 앞에서부터 0,1,2,3,4 / 역방향 앞에서부터 -5,-4,-3,-2,-1
#(n-1) - 아 0부터 시작하는구나 역방향 거의 안씀
# 길이 : len

#a = "hello"
#print(len(a))
#print(a[2]) # l이 나오겠지
#print(a[4])  # 0가 나옴


#실습. 카메라ID에서 정보 추출

#CAM_ID = "CAM03"
#print(CAM_ID[0]) 
#print(CAM_ID[1])
#print(CAM_ID[2])
#print(CAM_ID[3])
#print(CAM_ID[4])
#print(CAM_ID[5]) # 존재하지 않으니 오류가 나올 수 밖에 없음
#worker_name = input("이름을 입력하세요.")
#print(len(worker_name))

#문자열 슬라이싱 - cam01 : [0:3(끝 미포함)] - cam만 나옴
#[0:3] = 0<= n <3

#worker_id = "w2026045"
#print(worker_id[5:]) # [5:(마지막 자리라면 생략)] - 045 결과값

#실습 타임스탬프 슬라이싱

#STEP1
#time = "2026-04-30 09:15:23"
#print(time[0:4]) #연
#print(time[5:7]) #월
#print(time[8:11]) #일
#print(time[11:13]) #시
#print(time[14:16]) #분
#print(time[17:]) #초

#STEP2 음수 인덱스
# 여는 따옴표가 0번이라, 날짜와 시각 사이 공백이 11번이다.
# 0~20 = 시작, 21 = 구분 공백, 22~ = 메시지, -4~ = 끝
#log = '"2026-04-30 09:15:23" 안전모 미착용'
#print(log[:21])  # 시작
#print(log[22:])  # 메시지
#print(log[-4:])  # 끝

#STEP3 스텝 활용
#c = "VISIONAI"
#print(c[::-1])  # 역순
#print(c[::2])   # 2글자씩

# X 잘못 - camera_id[0] = "X"
# o 올바름 - new_id = "X" + camera_id
# 메서드도 name = name.upper() - 소문자를 대문자로 대신 
#name = "abc"
#name = name.upper()
#print(name)

#문자열 메서드(함수) - len(),print() 이런 것들 name.upper() 이게 함수 뭐뭐.
#upper() - xowns.upper()대문자, xowns.lower()소문자, xowns.strip()공백 제거,ㅣ(왼쪽),r(오른쪽)("*")

#name = "          park tae jun        "
#print(f"[{name.strip()}]")
#print(f"[{name.lstrip()}]")
#print(f"[{name.rstrip()}]")

#name = "*********qkrxowns*****"
#print(name.strip("*")) - qkrxowns

