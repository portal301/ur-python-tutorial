# 블렌드 50 mm로 같은 사각형 3바퀴
# 실행: 오른쪽 위 실행 버튼(▶). 위험하면 비상 정지 버튼
import socket
import time

ROBOT_IP = "192.168.1.104"     # 로봇 IP로 바꾸기

script = """
def cycle_b():
  home = [d2r(0), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  movej(home, a=1.0, v=0.6)
  c = get_forward_kin(home)   # 사각형의 가운데 점
  # p1 ~ p4: 가운데에서 X, Y로 0.1 m씩 떨어진 네 모서리
  p1 = p[c[0]-0.1, c[1]-0.1, c[2], c[3], c[4], c[5]]
  p2 = p[c[0]+0.1, c[1]-0.1, c[2], c[3], c[4], c[5]]
  p3 = p[c[0]+0.1, c[1]+0.1, c[2], c[3], c[4], c[5]]
  p4 = p[c[0]-0.1, c[1]+0.1, c[2], c[3], c[4], c[5]]
  movel(p1, a=0.5, v=0.25)
  sleep(2.0)   # 시간을 재기 전 2초 멈춤
  i = 0
  while (i < 3):   # 3바퀴
    movel(p2, a=0.5, v=0.25, r=0.05)   # 모서리를 둥글게 지나감
    movel(p3, a=0.5, v=0.25, r=0.05)
    movel(p4, a=0.5, v=0.25, r=0.05)
    movel(p1, a=0.5, v=0.25)   # 한 바퀴의 끝에는 정확히 도착
    i = i + 1
  end
  sleep(2.0)
end

cycle_b()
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
