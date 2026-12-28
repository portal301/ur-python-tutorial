# 두 점 왕복을 3번 반복하고 걸린 시간 재기
# 실행: 오른쪽 위 실행 버튼(▶). 위험하면 비상 정지 버튼
import socket
import time

ROBOT_IP = "192.168.1.104"     # 로봇 IP로 바꾸기

script = """
def loop_timer():
  # A와 B는 Base 각도만 다름 (-20도, 20도)
  qA = [d2r(-20), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  qB = [d2r(20), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  global t = 0.0   # 걸린 시간(초)
  thread timer():   # 움직이는 동안 옆에서 시간을 더함
    while (True):
      t = t + get_steptime()
      sync()
    end
  end
  movej(qA, a=1.4, v=1.05)
  watch = run timer()   # 타이머 시작
  i = 0
  while (i < 3):   # 3번 반복
    movej(qB, a=1.4, v=1.05)
    movej(qA, a=1.4, v=1.05)
    i = i + 1
  end
  kill watch   # 타이머 중지
  popup(t, title="Time (s)")   # 티치펜던트에 시간 표시
end

loop_timer()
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
