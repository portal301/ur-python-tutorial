# my_robot.script 를 로봇으로 보내는 프로그램 (따라 하기용)
# - 실행: python send_my.py            → 숫자가 정한 범위 안인지 검사한 뒤 보냄
#         python send_my.py 3          → steps 폴더의 3단계 완성본을 보냄
# - 로봇이 움직이는 동안 Enter 를 누르면 로봇이 멈춤. 위험할 때는 Enter 가 아니라 비상 정지 버튼을 누름
import glob
import os
import re
import socket
import sys
import time

ROBOT_IP = "192.168.1.104"     # 로봇 IP. 티치펜던트의 설정 → 시스템 → 네트워크에서 확인
PORT = 30002                   # 로봇이 스크립트를 받는 포트

FOLDER = os.path.dirname(os.path.abspath(__file__))
STOP = "def stop_now():\n  stopj(2.0)\nend\n"
HOME = "home=[d2r(0),d2r(-90),d2r(90),d2r(-90),d2r(-90),d2r(0)]"
NUMBER = r"-?\d*\.?\d+"


def check(lines):
    """범위를 벗어난 숫자를 찾아 보여 줄 말 목록으로 반환. 비어 있으면 통과"""
    found = []
    words = [line.split()[0] for line in lines if line.strip()]
    if sum(w in ("def", "while", "if") for w in words) != words.count("end"):
        found.append("end 개수가 맞지 않음. def, while, if마다 end가 하나씩 있어야 함")
    for number, line in enumerate(lines, 1):
        code = re.sub(r"\s+", "", line)
        if code.startswith("home=") and code != HOME:
            found.append(f"{number}번째 줄: home 줄은 바꾸지 않음")
        for name, value in re.findall(rf"\b([av])=({NUMBER})", code):
            limit = 1.0 if name == "a" else 0.5
            if not 0 < float(value) <= limit:
                found.append(f"{number}번째 줄: {name}={value}. 0보다 크고 {limit} 이하여야 함")
        for x, y, z in re.findall(rf"p\[({NUMBER}),({NUMBER}),({NUMBER}),", code):
            if max(abs(float(x)), abs(float(y))) > 0.1 or not 0 <= float(z) <= 0.1:
                found.append(f"{number}번째 줄: 이동 거리가 범위 밖. X·Y는 -0.1 ~ 0.1, Z는 0 ~ 0.1 (단위 m)")
    return found


def send(text):
    """로봇으로 보내고, 1초 동안 로봇이 돌려준 내용을 반환"""
    reply = b""
    try:
        with socket.create_connection((ROBOT_IP, PORT), timeout=5) as s:
            s.recv(4096)
            s.sendall(text.encode("utf-8"))
            end = time.time() + 1.0
            while time.time() < end:
                reply += s.recv(65536)
    except OSError as e:
        raise SystemExit(f"로봇({ROBOT_IP})에 보내지 못함: {e}\n"
                         "확인할 것: 로봇 IP, 네트워크 케이블, 로봇 전원, 원격 제어 상태")
    return reply


def main():
    path = os.path.join(FOLDER, "my_robot.script")
    if len(sys.argv) > 1:
        steps = glob.glob(os.path.join(FOLDER, "steps", f"step{sys.argv[1]}_*.script"))
        if not steps:
            raise SystemExit(f"없는 단계: {sys.argv[1]}")
        path = steps[0]
    with open(path, encoding="utf-8-sig") as f:
        lines = [line.split("#")[0].rstrip() for line in f.read().split("\n")]    # 주석은 빼고 보냄
    problems = check(lines)
    if problems:
        raise SystemExit("\n".join(problems) + "\n아직 보내지 않음. 고쳐서 저장한 뒤 다시 실행")
    input(f"{os.path.basename(path)}: 로봇 주변에 사람과 물체가 없으면 Enter: ")
    reply = send("\n".join(lines).rstrip() + "\n")
    wrong_line = re.search(rb"syntax_error_on_line:(\d+)", reply)
    wrong_name = re.search(rb"compile_error_name_not_found:(\w+)", reply)
    if wrong_line:
        raise SystemExit(f"로봇이 읽지 못함: {wrong_line[1].decode()}번째 줄이나 바로 윗줄의 괄호, 쉼표 확인")
    if wrong_name:
        raise SystemExit(f"로봇이 모르는 이름: {wrong_name[1].decode()}. 철자 확인")
    print("보냄. 로봇이 움직이지 않으면 원격 제어 상태인지 확인")
    input("로봇을 멈추려면 Enter (다 움직였으면 Enter로 끝내기): ")
    send(STOP)


if __name__ == "__main__":
    main()
