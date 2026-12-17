# Primary interface
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작
sys.path.append(os.path.abspath("../.."))                 # 맨 위 폴더의 ur_config.py 사용
from ur_config import ROBOT_IP, sendScriptFile

import socket

PORT_PRIMARY_CLIENT = 30001
PORT_SECONDARY_CLIENT = 30002

## Phase2: elaborate the functions

if __name__ == "__main__":
    robot_url = ROBOT_IP
    # script_path = "scripts/example_urcaps_schunk.script"
    # script_path = "scripts/example_urcaps_onrobot.script"
    script_path = "scripts/urcaps_copy5.script"
    sendScriptFile(robot_url, script_path, PORT_PRIMARY_CLIENT)


