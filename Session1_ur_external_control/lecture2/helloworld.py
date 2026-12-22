import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작
sys.path.append(os.path.abspath("../.."))                 # 맨 위 폴더의 ur_config.py 사용
from ur_config import ROBOT_IP

import socket
import time

robot_url = ROBOT_IP
script = """
def helloworld():
    popup("Happy learning!")
end
"""

socketPrimaryClient = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# change the robot IP address here
socketPrimaryClient.connect((robot_url, 30001)) # 30001 --> Primary interface
socketPrimaryClient.send((script + "\n").encode())
time.sleep(0.5) # 로봇이 다 받을 때까지 잠깐 기다리기
socketPrimaryClient.close()



# PORT_PRIMARY_CLIENT = 30001
# PORT_SECONDARY_CLIENT = 30002

# ## Phase1: Make 'helloworld example' more neat
# def sendScriptViaPrimaryClient(robot_url, script):
#     socketPrimaryClient = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#     socketPrimaryClient.connect((robot_url, PORT_PRIMARY_CLIENT))
#     socketPrimaryClient.send((script + "\n").encode())
#     socketPrimaryClient.close()

# def sendScriptViaSecondaryClient(robot_url, script):
#     socketSecondaryClient = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#     socketSecondaryClient.connect((robot_url, PORT_SECONDARY_CLIENT))
#     socketSecondaryClient.send((script + "\n").encode())
#     socketSecondaryClient.close()

# sendScriptViaPrimaryClient(robot_url=robot_url, script=script)