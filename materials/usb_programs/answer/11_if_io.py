# 디지털 입력 0번이 켜지면 출력 0번 켜기
# 실행: 오른쪽 위 실행 버튼(▶). 위험하면 비상 정지 버튼
import socket
import time

ROBOT_IP = "192.168.1.104"     # 로봇 IP로 바꾸기

script = """
def if_io():
  while (True):   # 정지할 때까지 반복
    if (get_standard_digital_in(0) == True):   # 입력 0번이 켜져 있으면
      set_standard_digital_out(0, True)   # 출력 0번 켜기
    else:   # 아니면
      set_standard_digital_out(0, False)   # 출력 0번 끄기
    end
    sleep(0.5)   # 0.5초 기다린 뒤 다시 확인
  end
end

if_io()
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
