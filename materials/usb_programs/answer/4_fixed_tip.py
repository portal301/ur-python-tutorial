# 툴 끝점은 한 점에 두고 로봇 팔만 기울임
# 실행: 오른쪽 위 실행 버튼(▶). 위험하면 비상 정지 버튼
import socket
import time

ROBOT_IP = "192.168.1.104"     # 로봇 IP로 바꾸기

script = """
def fixed_tip():
  home = [d2r(0), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  movej(home, a=1.0, v=0.6)
  sleep(1.0)
  p0 = get_target_tcp_pose()   # 지금 툴 끝점의 위치와 방향
  tilt = 20   # 기울이는 각도(도). 10 ~ 25
  total = 16.0   # 움직이는 시간(초)
  t = 0.0
  while (t < total):
    amp = d2r(tilt)
    if (t < 2.0):   # 처음 2초는 천천히 기울임
      amp = d2r(tilt) * (1 - cos(t/2.0*3.141593))/2
    elif (t > total - 2.0):   # 마지막 2초는 천천히 되돌림
      amp = d2r(tilt) * (1 - cos((total - t)/2.0*3.141593))/2
    end
    w = 2*3.141593*t/6.0   # 6초에 한 바퀴 도는 각도
    rx = amp*cos(w)
    ry = amp*sin(w)
    pt = pose_trans(p0, p[0, 0, 0, rx, ry, 0])   # 위치는 그대로, 방향만 바꿈
    servoj(get_inverse_kin(pt, get_target_joint_positions()), t=0.008, lookahead_time=0.1, gain=300)
    t = t + 0.008   # 다음 시각으로
  end
  stopj(1.0)
  movej(home, a=1.0, v=0.4)
end

fixed_tip()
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
