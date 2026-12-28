# 대면 시작! - 개인 프로젝트
# 기획 - 제작 - 시험 - 발표
# 사진 - 지피티, 기록 - 클로드

# 준비작동식 스프링클러 작동 및 화재경보 시뮬레이션 (기획서: project.txt)
# 이 파일을 실행하면 sprinkler_sim 폴더의 프로그램이 열린다.
#   sprinkler_sim/simulator.py : 설비 작동 조건
#   sprinkler_sim/app.py       : Gradio 화면
#   sprinkler_sim/settings.json: 온도, 충수 시간 등 설정값
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent / "sprinkler_sim"
sys.path.insert(0, str(FOLDER))              # 어느 위치에서 실행해도 app.py를 찾게 한다

from app import demo  # 위에서 폴더를 등록한 뒤에 가져와야 한다

if __name__ == "__main__":
    demo.launch(inbrowser=True)              # 브라우저가 자동으로 열린다
