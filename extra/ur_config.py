# 모든 로봇 예제가 같이 쓰는 설정 파일
# - 로봇 IP: 이 폴더의 robot_ip.txt 에 적힌 값을 사용합니다. 파일이 없으면 DEFAULT_ROBOT_IP 를 사용합니다.
#     만드는 법 (이 폴더에서):  python ur_config.py 192.168.1.104
# - 그리퍼: 이 폴더의 gripper.txt 에 적힌 값을 사용합니다. 파일이 없으면 DEFAULT_GRIPPER 를 사용합니다.
#     만드는 법 (이 폴더에서):  python ur_config.py rg2ft      (IP와 같이 써도 됩니다: python ur_config.py 192.168.1.104 rg2ft)
#     그리퍼 예제는 scripts/이름_<그리퍼>.script 를 골라서 로봇에 보냅니다.
# - PC IP: 로봇과 통신하는 네트워크의 내 IP를 자동으로 찾습니다. 직접 적을 필요가 없습니다.
# - .script 파일의 server_ip 는 로봇에 보낼 때 자동으로 내 PC IP로 바뀝니다. (파일은 바뀌지 않음)
import ipaddress
import os
import re
import socket
import sys
import threading
import time

DEFAULT_ROBOT_IP = "192.168.1.104"
PORT_PRIMARY_CLIENT = 30001
GRIPPERS = ("2fg7", "rg2ft")     # 그리퍼를 추가하면 scripts/ 에 이름_<그리퍼>.script 도 같이 추가
DEFAULT_GRIPPER = "rg2ft"

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
ROBOT_IP_FILE = os.path.join(ROOT_DIR, "robot_ip.txt")
GRIPPER_FILE = os.path.join(ROOT_DIR, "gripper.txt")


def load_robot_ip():
    """robot_ip.txt 에서 로봇 IP 읽기. 없으면 기본값"""
    if not os.path.exists(ROBOT_IP_FILE):
        return DEFAULT_ROBOT_IP
    with open(ROBOT_IP_FILE, 'r', encoding='utf-8-sig') as file:
        ip = file.read().strip()
    try:
        ipaddress.IPv4Address(ip)
    except ValueError:
        raise SystemExit(f"[ur_config] robot_ip.txt 의 값이 올바른 IP가 아닙니다: '{ip}'  (예: 192.168.1.104)")
    return ip


def load_gripper():
    """gripper.txt 에서 그리퍼 이름 읽기. 없으면 기본값"""
    if not os.path.exists(GRIPPER_FILE):
        return DEFAULT_GRIPPER
    with open(GRIPPER_FILE, 'r', encoding='utf-8-sig') as file:
        gripper = file.read().strip().lower()
    if gripper not in GRIPPERS:
        raise SystemExit(f"[ur_config] gripper.txt 의 값이 올바른 그리퍼가 아닙니다: '{gripper}'  (가능한 값: {', '.join(GRIPPERS)})")
    return gripper


def find_pc_ip(robot_ip):
    """로봇과 통신할 때 쓰이는 내 PC의 IP 찾기 (실제로 데이터를 보내지는 않음)"""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect((robot_ip, PORT_PRIMARY_CLIENT))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"      # 네트워크에 연결되어 있지 않음
    finally:
        s.close()


ROBOT_IP = load_robot_ip()
GRIPPER = load_gripper()
PC_IP = find_pc_ip(ROBOT_IP)


def getScriptFromPath(script_path):
    """스크립트 파일을 읽고, server_ip 를 내 PC IP로 바꿔서 반환"""
    # newline='' + '\r' 제거: 주석 안에 섞인 '\r' 이 줄바꿈으로 바뀌어 컴파일 에러가 나는 것을 막음
    with open(script_path, 'r', encoding='utf-8', newline='') as file:
        script = file.read().replace('\r', '')
    return re.sub(r'^(\s*server_ip\s*=\s*)("[^"\n]*"|__SERVER_IP__)',
                  lambda m: f'{m.group(1)}"{PC_IP}"', script, flags=re.MULTILINE)


def sendScript(robot_url, script, port=PORT_PRIMARY_CLIENT):
    """로봇에 스크립트 보내기"""
    socketClient = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socketClient.settimeout(5)
    try:
        socketClient.connect((robot_url, port))
    except OSError as e:
        socketClient.close()
        raise SystemExit(f"[ur_config] 로봇({robot_url})에 연결하지 못했습니다: {e}\n"
                         f"  - 로봇 IP가 맞나요? 다르면: python ur_config.py 로봇IP  (ur_config.py가 있는 폴더에서 실행)\n"
                         f"  - 로봇과 같은 네트워크인가요? (내 PC IP: {PC_IP})\n"
                         f"  - 로봇이 켜져 있고 원격 제어(Remote) 모드인가요?")
    socketClient.sendall((script + "\n").encode())
    # 바로 닫으면 긴 스크립트는 로봇이 다 받기 전에 끊김 → 뒤에서 2초 동안 연결을 유지한 뒤 닫음
    # (별도 스레드라서 그동안에도 서버가 로봇의 요청에 답할 수 있음)
    threading.Thread(target=_close_later, args=(socketClient,)).start()


def _close_later(socketClient, seconds=2.0):
    end_time = time.time() + seconds
    socketClient.settimeout(0.5)
    try:
        while time.time() < end_time:
            try:
                if not socketClient.recv(4096):
                    break
            except socket.timeout:
                pass
    except OSError:
        pass
    finally:
        socketClient.close()


def sendScriptFile(robot_url, script_path, port=PORT_PRIMARY_CLIENT):
    """스크립트 파일을 읽어서 로봇에 보내기"""
    print(f"[ur_config] 로봇 IP: {robot_url} / 내 PC IP: {PC_IP}")
    sendScript(robot_url, getScriptFromPath(script_path), port)


if __name__ == "__main__":
    # 인자는 순서 상관없이 로봇 IP와 그리퍼 이름을 받는다. 하나만 줘도 된다.
    for arg in sys.argv[1:]:
        arg = arg.strip()
        if arg.lower() in GRIPPERS:
            GRIPPER = arg.lower()
            with open(GRIPPER_FILE, 'w', encoding='utf-8') as file:
                file.write(GRIPPER + "\n")
            print("gripper.txt 에 저장했습니다.")
            continue
        try:
            ROBOT_IP = str(ipaddress.IPv4Address(arg))
        except ValueError:
            raise SystemExit(f"올바른 IP나 그리퍼 이름이 아닙니다: {arg}\n"
                             f"  예: python ur_config.py 192.168.1.104 {DEFAULT_GRIPPER}   (그리퍼: {', '.join(GRIPPERS)})")
        with open(ROBOT_IP_FILE, 'w', encoding='utf-8') as file:
            file.write(ROBOT_IP + "\n")
        PC_IP = find_pc_ip(ROBOT_IP)
        print("robot_ip.txt 에 저장했습니다.")
    print(f"로봇 IP: {ROBOT_IP}")
    print(f"내 PC IP: {PC_IP}")
    print(f"그리퍼: {GRIPPER}")
