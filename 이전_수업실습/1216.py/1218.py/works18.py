# image.png 이미지를 읽어서 화면에 출력해줘
import cv2

img = cv2.imread("image.png")            # safety 폴더에 있는 image.png를 읽는다
if img is None:                          # 파일을 못 찾으면 None이 된다
    print("image.png를 찾을 수 없습니다. safety 폴더에서 실행했는지 확인하세요.")
else:
    cv2.imshow("image.png", img)         # 새 창에 사진을 띄운다
    cv2.waitKey(0)                       # 아무 키나 누를 때까지 기다린다
    cv2.destroyAllWindows()              # 창을 닫는다
