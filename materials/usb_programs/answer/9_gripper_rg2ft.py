# RG2-FT 그리퍼를 닫고 2초 뒤 열기. 로봇 팔은 움직이지 않음
# 실행: 오른쪽 위 실행 버튼(▶). 위험하면 비상 정지 버튼
# rg2ft_grip은 그리퍼 회사가 만든 명령. practice 폴더의 rg2ft_library.script에 들어 있음
import os
import socket
import time

ROBOT_IP = "192.168.1.104"     # 로봇 IP로 바꾸기

script = """
rg2ft_grip(20.0, 20.0)   # 폭 20 mm까지 힘 20 N으로 닫기
sleep(2.0)   # 2초 기다리기
rg2ft_grip(50.0, 20.0)   # 폭 50 mm까지 열기
"""

folder = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(folder, "..", "practice", "rg2ft_library.script"), encoding="utf-8") as f:
    library = f.read()
script = "def gripper():\n" + library + script + "end\n"     # 명령 모음과 함께 하나로 묶어 보냄


def send(text):
    robot = socket.create_connection((ROBOT_IP, 30002), timeout=5)
    robot.sendall(text.encode())
    end = time.time() + 1          # 스크립트를 다 받을 때까지 1초 동안 연결 유지
    while time.time() < end:
        robot.recv(65536)
    robot.close()


input("로봇 주변에 사람과 물체가 없으면 Enter: ")
send(script)
input("보냄. 로봇을 멈추려면 Enter (다 움직였으면 Enter로 끝내기): ")
send("stopj(2.0)\n")
