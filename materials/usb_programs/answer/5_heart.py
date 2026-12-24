# 툴 끝점이 공중에 하트를 그림
# 실행: 오른쪽 위 실행 버튼(▶). 위험하면 비상 정지 버튼
import socket
import time

ROBOT_IP = "192.168.1.104"     # 로봇 IP로 바꾸기

script = """
def heart():
  home = [d2r(0), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  movej(home, a=1.0, v=0.6)
  sleep(1.0)
  p0 = get_target_tcp_pose()   # 지금 툴 끝점의 위치와 방향
  k = 0.004   # 하트 크기. 0.003 ~ 0.005
  total = 10.0   # 그리는 시간(초). 10 ~ 20
  t = 0.0
  while (t <= total):
    u = 2*3.141593*(1 - cos(3.141593*t/total))   # 0부터 두 바퀴까지 커지는 각도
    s = sin(u)
    dx = k*16*s*s*s   # 가로 이동량
    dy = k*(13*cos(u) - 5*cos(2*u) - 2*cos(3*u) - cos(4*u) - 5)   # 세로 이동량
    pt = pose_trans(p0, p[dx, dy, 0, 0, 0, 0])   # p0에서 dx, dy만큼 옮긴 위치
    servoj(get_inverse_kin(pt, get_target_joint_positions()), t=0.008, lookahead_time=0.1, gain=300)
    t = t + 0.008   # 다음 시각으로
  end
  stopj(1.0)
  movej(home, a=1.0, v=0.4)
end

heart()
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
