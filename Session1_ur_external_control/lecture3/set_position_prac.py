import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작
sys.path.append(os.path.abspath("../.."))                 # 맨 위 폴더의 ur_config.py 사용
from ur_config import GRIPPER, ROBOT_IP, sendScriptFile

# 스크립트 파일을 로봇에 보내기만 하는 예제입니다.
# 로봇의 움직임은 아래 스크립트 파일의 맨 아래 "여기부터 연습하는 부분" 에서 바꿉니다.
script_path = f"scripts/set_position_prac_{GRIPPER}.script"   # 그리퍼 설정: python ur_config.py rg2ft
# script_path = f"scripts/set_position_prac_answer_{GRIPPER}.script"   # 정답을 실행해 보려면 이 줄의 # 을 지우세요

if __name__ == "__main__":
    if not os.path.exists(script_path):
        sys.exit(f"이 예제는 아직 {GRIPPER} 그리퍼용 스크립트가 없습니다. ({script_path})")
    sendScriptFile(ROBOT_IP, script_path)
    print("스크립트를 로봇에 보냈습니다. 로봇이 안 움직이면 펜던트의 로그(Log) 탭을 확인하세요.")
