
#debug_practice.py
age1 = input("작업자 1 나이: ")
age2 = input("작업자 2 나이: ")
print(f"DEBUG: age1={age1}, type ={type(age1)}")

total = age1 + age2  # str +str 1

#수정: int로 변환
age1 = int(input("작업자 1: "))
age2 = int(input("작업자 2: "))
print(f"평균: {(age1+age2)/2}")