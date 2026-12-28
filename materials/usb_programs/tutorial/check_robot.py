# 로봇과 연결되는지 확인. 로봇은 움직이지 않고, 티치펜던트에 Hello 창만 뜸
import socket

ROBOT_IP = "192.168.1.104"     # 로봇 IP로 바꾸기

robot = socket.create_connection((ROBOT_IP, 30002), timeout=5)
robot.sendall(b'popup("Hello")\n')
robot.recv(4096)
robot.close()
print("보냄")
