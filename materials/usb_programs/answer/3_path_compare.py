# 같은 두 점을 MoveJ와 MoveL로 왕복
# 실행: 오른쪽 위 실행 버튼(▶). 위험하면 비상 정지 버튼
import socket
import time

ROBOT_IP = "192.168.1.104"     # 로봇 IP로 바꾸기

script = """
def path_compare():
  # A와 B는 Base 각도만 다름 (-45도, 45도)
  qA = [d2r(-45), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  qB = [d2r(45), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  pA = get_forward_kin(qA)   # 관절 각도를 툴 끝점의 위치로 바꿈
  pB = get_forward_kin(qB)
  movej(qA, a=1.0, v=0.6)
  sleep(1.0)
  i = 0
  while (i < 2):
    movej(qB, a=1.0, v=0.6)   # 관절을 돌려 B로. 곡선
    sleep(1.0)
    movej(qA, a=1.0, v=0.6)   # 관절을 돌려 A로. 곡선
    sleep(1.0)
    movel(pB, a=0.5, v=0.2)   # 직선으로 B로
    sleep(1.0)
    movel(pA, a=0.5, v=0.2)   # 직선으로 A로
    sleep(1.0)
    i = i + 1
  end
end

path_compare()
"""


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
