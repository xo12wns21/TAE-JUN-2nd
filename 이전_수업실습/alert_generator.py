# match-case : 값이 무엇인지 판단하여 분기하는 구문 

geade = input("등급 (A/B/C/D/F): ").upper()

match geade:
    case "A":
        print("서울대학교 입학을 축하드립니다.")
    case "B":
        print("성균관대학교 입학을 축하드립니다.")
    case "C":
        print("동국대학교 입학을 축하드립니다.")
    case "D":
        print("전남대학교 입학을 축하드립니다.")
    case "F":
        print("저와 같은 학교입니다.")

event = input("이벤트 (위험감지/PPE미착용/출입증없음/정상감지)").strip()
match event:
    case "위험감지":
        print("관제실 알림")
    case "PPE미착용":
        print("관리자 호출")
    case "출입증없음":
        print("출입금지")
    case "정상감지":
        print(" 정상처리")

zone =input("작업자 (박태준/김정심/이태형/유동준/김홍수)").strip().upper()
match zone:
    case "박태준":
        print("A구역 이동")
    case "김정심":
        print("B구역 이동")
    case "이태형":
        print("C구역 이동")
    case "유동준":
        print("D구역 이동")
    case "김홍수":
        print("E구역 이동")