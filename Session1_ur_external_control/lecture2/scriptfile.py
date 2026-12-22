# Primary interface
import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작
sys.path.append(os.path.abspath("../.."))                 # 맨 위 폴더의 ur_config.py 사용
from ur_config import ROBOT_IP

import socket
import time

PORT_PRIMARY_CLIENT = 30001
PORT_SECONDARY_CLIENT = 30002


## Phase2: elaborate the functions
def getScriptFromPath(script_path):
    # Open the file in read mode
    with open(script_path, 'r', encoding='utf-8') as file:
        # Read the contents of the file
        script = file.read()
        # print(script)
    return script

def sendScript(robot_url, script, port=PORT_PRIMARY_CLIENT):
    socketClient = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socketClient.connect((robot_url, port))
    socketClient.sendall((script + "\n").encode())
    time.sleep(0.5)   # 로봇이 다 받을 때까지 잠깐 기다리기
    socketClient.close()

def sendScriptFile(robot_url, script_path, port=PORT_PRIMARY_CLIENT):
    script = getScriptFromPath(script_path)
    sendScript(robot_url, script, port)

if __name__ == "__main__":
    robot_url = ROBOT_IP
    script_path = "scripts/helloworld.script"
    # script_path = "scripts/slowmove.script"
    # script_path = "scripts/freedrive.script"
    # script_path = "scripts/io_control.script"
    sendScriptFile(robot_url, script_path, PORT_PRIMARY_CLIENT)
    # sendScriptFile(robot_url, script_path, PORT_SECONDARY_CLIENT)



