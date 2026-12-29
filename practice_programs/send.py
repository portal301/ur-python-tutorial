# 로봇 스크립트(.script)를 로봇으로 보내는 프로그램. 이 파일 하나만 사용
# 실행 버튼(▶)을 누르고 아래쪽 터미널에 입력
#   0        연결 확인. 티치펜던트에 Hello 창이 뜨고 로봇은 움직이지 않음
#   1 ~ 9    practice 폴더의 실습 파일을 검사하고, 빈칸이 모두 맞으면 보냄
#   3f       강사용. 3번의 전체 코드를 보냄. practice_programs 옆에 answer 폴더가 있어야 함
#   3r       3번의 실습 파일을 처음 상태로 되돌림. 쓴 내용은 지워짐
#   heart    demo 폴더의 파일은 번호 대신 이름을 써서 보냄
# 실행하면 먼저 3일차 카메라 실습에 쓰는 패키지가 있는지 보고, 없으면 설치함. 인터넷이 필요하고 7분쯤 걸림
import glob
import importlib.util
import json
import os
import re
import socket
import subprocess
import sys
import textwrap
import threading
import time

ROBOT_IP = "192.168.1.104"     # 로봇의 IP 주소로 바꾸기. 내 PC의 가상 로봇(URSim)이면 "127.0.0.1"
CAMERA = {"pyrealsense2": "pyrealsense2", "cv2": "opencv-python", "ultralytics": "ultralytics"}      # 카메라 실습에 쓰는 패키지. 불러오는 이름: 설치하는 이름

URSIM = ROBOT_IP in ("127.0.0.1", "localhost")
PORTS = [30002, 32002] if URSIM else [30002]      # 로봇이 스크립트를 받는 포트. URSim은 32002로 열어 둔 경우도 있음
FOLDER = os.path.dirname(os.path.abspath(__file__))      # 이 파일이 있는 폴더. 어디에 복사해도 여기서부터 찾음


def read(*path):
    with open(os.path.join(FOLDER, *path), encoding="utf-8-sig") as f:
        return f.read()


def code_lines(text):
    """주석과 빈 줄을 뺀 줄만 (줄 번호, 내용)으로 반환"""
    lines = [(n, line.split("#")[0].rstrip()) for n, line in enumerate(text.split("\n"), 1)]
    return [(n, line) for n, line in lines if line.strip()]


def fits(item, line):
    """원래 있던 줄(글자) 또는 빈칸(검사식)과 모양이 맞는지. 띄어쓰기 차이는 무시"""
    line = re.sub(r"\s+", "", line)
    if isinstance(item, str):
        return re.sub(r"\s+", "", item) == line
    return re.fullmatch(item["re"], line)


def check(text, items):
    """빈칸을 검사해 (모두 맞는지, 보여 줄 말 목록)을 반환"""
    lines, messages, ok = code_lines(text), [], True
    for k, item in enumerate(items):
        number, line = lines[0] if lines else (0, "")
        found = fits(item, line)
        if isinstance(item, str):
            if not found:
                now = f"{number}번째 줄이 다름: {line.strip()}" if lines else "뒤쪽 줄이 지워짐"
                return False, messages + [f"{now}\n   원래 줄: {item.strip()}"]
        elif not found:
            ok = False
            rest = items[k + 1:]
            until = next((i for i, x in enumerate(rest) if isinstance(x, str)), len(rest) - 1)
            if not lines or any(fits(x, line) for x in rest[:until + 1]):
                messages.append(f"{item['mark']} 비어 있음")
                continue                  # 이 줄은 다음 빈칸이나 원래 줄에서 다시 확인
            messages.append(f"{item['mark']} 다시 확인: {line.strip()}\n   힌트: {item['hint']}")
        elif all(low <= float(v) <= high for v, (low, high) in zip(found.groups(), item["range"])):
            messages.append(f"{item['mark']} 맞음: {line.strip()}")
        else:
            ok = False
            messages.append(f"{item['mark']} 숫자가 범위를 벗어남: {line.strip()}\n   힌트: {item['hint']}")
        lines = lines[1:]
    if lines:
        return False, messages + [f"{lines[0][0]}번째 줄은 원래 없던 줄: {lines[0][1].strip()}"]
    return ok, messages


def send(text):
    """로봇으로 보내고, 스크립트를 다 받을 때까지 1초 동안 연결 유지"""
    error = None
    for port in PORTS:
        try:
            robot = socket.create_connection((ROBOT_IP, port), timeout=5)
        except OSError as e:
            error = e
            continue
        with robot:
            try:
                robot.sendall(text.encode())
                end = time.time() + 1.0
                while time.time() < end:
                    if not robot.recv(65536):
                        raise OSError("로봇이 연결을 끊음")
            except OSError as e:      # 접속한 뒤의 오류. 이미 받았을 수 있으므로 다시 보내지 않음
                print(f"보냈지만 로봇의 답이 끊김: {e}\n로봇이 이미 받았을 수 있음. 다시 보내지 말고 로봇이 움직이는지, 티치펜던트에 창이 떴는지 먼저 확인\n위험하면 비상 정지 버튼 누르기")
        return
    raise SystemExit(f"로봇({ROBOT_IP})에 보내지 못함: {error}\n"
                     "실제 로봇: 로봇 IP, 랜 케이블, 로봇 전원, 원격 제어 상태 확인\n"
                     "URSim: send.py의 ROBOT_IP를 127.0.0.1로 바꾸고 저장, URSim이 켜져 있는지 확인")


def pack(text):
    """주석을 빼고, 그리퍼를 쓰는 파일이면 그리퍼 회사의 명령 모음과 하나로 묶음"""
    text = "\n".join(line for _, line in code_lines(text)) + "\n"
    if "rg2ft_grip(" not in text:
        return text
    if URSIM:
        print("URSim에는 그리퍼가 없어서 그리퍼 명령을 1초 기다림으로 바꿔 보냄")
        library = "def rg2ft_grip(width, force):\n  sleep(1.0)\nend\n"
    else:
        library = read("library", "rg2ft_library.script")
    return "def program():\n" + textwrap.indent(library + text, "  ") + "end\n"      # 들여쓰지 않으면 로봇이 받지 못함


def confirm_and_send(text):
    """주변을 확인하게 한 뒤 보내고, Enter를 누르면 멈춤"""
    if input("로봇 주변에 사람과 물체가 없으면 Enter (그만두려면 q): ").strip():
        print("보내지 않음")      # 아무것도 쓰지 않은 Enter일 때만 보냄. q가 한글 ㅂ으로 들어가도 보내지 않음
        return
    send(text)
    input("보냄. 로봇을 멈추려면 Enter (다 움직였으면 Enter로 끝내기): ")
    send("stopj(2.0)\n")


def online():
    """패키지를 내려받는 곳(pypi.org)에 4초 안에 닿는지"""
    reached = []

    def connect():
        try:
            socket.create_connection(("pypi.org", 443), timeout=3).close()
            reached.append(True)
        except OSError:
            pass

    thread = threading.Thread(target=connect, daemon=True)
    thread.start()
    thread.join(4)
    return bool(reached)


def install_camera():
    """카메라 실습에 쓰는 패키지가 없으면 설치. 설치하지 못해도 로봇으로 보내는 일은 그대로 함"""
    missing = [name for module, name in CAMERA.items() if importlib.util.find_spec(module) is None]
    if not missing:
        return
    print("카메라 실습(3일차)에 쓰는 패키지가 없음:", ", ".join(missing))
    if not (3, 11) <= sys.version_info[:2] <= (3, 14):
        print(f"지금 파이썬은 {sys.version.split()[0]}. 카메라 패키지는 파이썬 3.11 ~ 3.14에만 설치됨\n"
              "터미널에 py install 3.13 입력 → VS Code 오른쪽 아래의 파이썬 버전을 눌러 3.13 선택 → send.py 다시 실행")
        return
    if not online():
        print("인터넷이 안 되어 설치하지 않음. 와이파이에 연결하고 send.py를 다시 실행하면 설치함")
        return
    print("지금 설치함. 7분쯤 걸리고, 끝나면 보낼 번호를 물음. 기다리지 않으려면 Ctrl + C")
    done = False
    try:
        for _ in range(2):      # 경로가 길다는 오류(Long Path)로 멈추면 같은 명령을 한 번 더 하면 됨
            done = subprocess.run([sys.executable, "-m", "pip", "install", "--disable-pip-version-check", *missing]).returncode == 0
            if done:
                break
    except KeyboardInterrupt:
        print("\n설치를 멈춤. send.py를 다시 실행하면 다시 설치함")
        return
    if done:
        print("카메라 패키지 설치 끝. 카메라를 꽂고 Day3/code 폴더의 0_check.py로 확인")
    else:
        print("카메라 패키지를 설치하지 못함. 로봇으로 보내는 일은 그대로 할 수 있음. 위에 나온 글을 강사에게 보여 주기")


def main():
    install_camera()
    data = json.loads(read("library", "check_data.json"))
    demos = sorted(os.path.basename(p)[:-len(".script")] for p in glob.glob(os.path.join(FOLDER, "demo", "*.script")))
    print("실습:", "  ".join(d["name"] for d in data.values()))
    print("이름으로 보내기:", "  ".join(demos))
    choice = input("보낼 번호나 이름 (0은 연결 확인): ").strip().lower()
    number, kind = (choice[:-1], choice[-1]) if choice[-1:] in ("f", "r") else (choice, "")
    if choice == "0":
        send('popup("Hello")\n')
        print("보냄. 티치펜던트에 Hello 창이 뜨면 연결된 것")
        return
    if choice in demos:
        text = read("demo", choice + ".script")
    elif number not in data:
        raise SystemExit(f"없는 번호나 이름: {choice}")
    elif kind == "r":
        if input(f"실습 {number}에 쓴 내용을 지우고 처음 상태로 되돌리려면 y 입력 후 Enter: ").strip().lower() == "y":
            with open(os.path.join(FOLDER, "practice", data[number]["name"] + "_practice.script"), "w", encoding="utf-8", newline="\n") as f:
                f.write(data[number]["practice"])
            print("처음 상태로 되돌림")
        return
    elif kind == "f":
        if not os.path.isdir(os.path.join(FOLDER, "..", "answer")):
            raise SystemExit(f"전체 코드는 강사용 answer 폴더에 있음. 실습 파일을 보내려면 f 없이 {number}만 쓰기")
        text = read("..", "answer", data[number]["name"] + ".script")
    else:
        text = read("practice", data[number]["name"] + "_practice.script")
        ok, messages = check(text, data[number]["items"])
        print("\n".join(messages))
        if not ok:
            raise SystemExit("아직 보내지 않음. 고쳐서 저장한 뒤 다시 실행")
    confirm_and_send(pack(text))


if __name__ == "__main__":
    main()
