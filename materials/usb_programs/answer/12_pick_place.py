# 정해진 두 위치 사이에서 물체 옮기기(Pick & Place). 로봇 팔이 움직임
# 실행: 오른쪽 위 실행 버튼(▶). 위험하면 비상 정지 버튼
# rg2ft_grip은 그리퍼 회사가 만든 명령. practice 폴더의 rg2ft_library.script에 들어 있음
import os
import socket
import time

ROBOT_IP = "192.168.1.104"     # 로봇 IP로 바꾸기

script = """
home = [d2r(0), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
movej(home, a=1.0, v=0.6)
c = get_forward_kin(home)   # 두 자리의 가운데 점
# 네 위치. 교육장에서는 티치펜던트에서 읽은 위치로 바꾸기
pick_up = p[c[0], c[1]-0.12, c[2], c[3], c[4], c[5]]   # 집기_위
pick = p[c[0], c[1]-0.12, c[2]-0.05, c[3], c[4], c[5]]   # 집기
place_up = p[c[0], c[1]+0.12, c[2], c[3], c[4], c[5]]   # 놓기_위
place = p[c[0], c[1]+0.12, c[2]-0.05, c[3], c[4], c[5]]   # 놓기
rg2ft_grip(70.0, 20.0)   # 열고 시작
movej(pick_up, a=1.0, v=0.6)
movel(pick, a=0.5, v=0.1)   # 똑바로 내려가기
rg2ft_grip(20.0, 20.0)   # 닫기
sleep(0.5)
movel(pick_up, a=0.5, v=0.1)   # 들어 올리기
movej(place_up, a=1.0, v=0.6)   # 옮기기
movel(place, a=0.5, v=0.1)
rg2ft_grip(70.0, 20.0)   # 열기
sleep(0.5)
movel(place_up, a=0.5, v=0.1)
"""

folder = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(folder, "..", "practice", "rg2ft_library.script"), encoding="utf-8") as f:
    library = f.read()
script = "def pick_place():\n" + library + script + "end\n"     # 명령 모음과 함께 하나로 묶어 보냄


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
