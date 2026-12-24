# 로봇 팔을 직선으로 펴다가 특이점에서 보호 정지
# 실행: 오른쪽 위 실행 버튼(▶). 위험하면 비상 정지 버튼
import socket
import time

ROBOT_IP = "192.168.1.104"     # 로봇 IP로 바꾸기

script = """
def singularity_elbow():
  home = [d2r(0), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  movej(home, a=1.0, v=0.6)   # 시작 자세로 이동
  sleep(1.0)
  p0 = get_forward_kin(home)   # home일 때 툴 끝점의 위치
  r = sqrt(p0[0]*p0[0] + p0[1]*p0[1])   # 베이스에서 툴 끝점까지의 거리
  # far: 같은 높이에서 바깥쪽으로 1 m 떨어진 위치. 로봇 팔이 닿지 않는 곳
  far = p[p0[0] + p0[0]/r, p0[1] + p0[1]/r, p0[2], p0[3], p0[4], p0[5]]
  movel(far, a=0.3, v=0.05)   # 직선으로 팔을 펴다가 특이점에서 보호 정지
end

singularity_elbow()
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
