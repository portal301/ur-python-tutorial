# 프리드라이브를 30초 동안 켬. 손으로 밀면 수평면 위에서만 움직임
# 실행: 오른쪽 위 실행 버튼(▶). 위험하면 비상 정지 버튼
import socket
import time

ROBOT_IP = "192.168.1.104"     # 로봇 IP로 바꾸기

script = """
def freedrive_plane():
  home = [d2r(0), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  movej(home, a=1.0, v=0.6)
  sleep(1.0)
  freedrive_mode(freeAxes=[1, 1, 0, 0, 0, 0])   # 앞뒤(X)와 좌우(Y)만 풀기
  sleep(30.0)   # 30초 동안 밀 수 있음
  end_freedrive_mode()   # 프리드라이브 끄기
end

freedrive_plane()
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
