# 연습용 스크립트의 빈칸을 검사하고, 모두 맞으면 로봇으로 보내는 프로그램
# - 이 파일을 실행 버튼(▶)으로 실행하고 번호를 입력하면 그 번호의 .script 파일을 검사하고 보냄
# - 번호 뒤에 r을 붙이면(예: 5r) 그 번호의 연습 파일을 처음 상태로 되돌림. 쓴 내용은 지워짐
# - 빈칸이 남았거나 숫자가 범위를 벗어나거나 다른 줄이 바뀌어 있으면 로봇으로 보내지 않음
# - 로봇이 움직이는 동안 Enter를 누르면 로봇이 멈춤. 위험할 때는 Enter가 아니라 비상 정지 버튼을 누름
import json
import os
import re
import socket
import time

ROBOT_IP = "192.168.1.104"     # 로봇 IP로 바꾸기. 티치펜던트의 설정 → 시스템 → 네트워크에서 확인
PORT = 30002                   # 로봇이 스크립트를 받는 포트

FOLDER = os.path.dirname(os.path.abspath(__file__))


def read(name):
    with open(os.path.join(FOLDER, name), encoding="utf-8-sig") as f:
        return f.read()


def code_lines(text):
    """주석과 빈 줄을 뺀 줄만 (줄 번호, 내용)으로 반환"""
    lines = [(n, line.split("#")[0].rstrip()) for n, line in enumerate(text.split("\n"), 1)]
    return [(n, line) for n, line in lines if line.strip()]


def squeeze(line):
    return re.sub(r"\s+", "", line)      # 띄어쓰기 차이는 무시


def fits(item, line):
    """원래 있던 줄(글자) 또는 빈칸(검사식)과 모양이 맞는지"""
    if isinstance(item, str):
        return squeeze(item) == squeeze(line)
    return re.fullmatch(item["re"], squeeze(line))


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
    """로봇으로 보내고, 1초 동안 로봇이 돌려준 내용을 반환"""
    reply = b""
    try:
        with socket.create_connection((ROBOT_IP, PORT), timeout=5) as robot:
            robot.sendall(text.encode())
            end = time.time() + 1.0      # 스크립트를 다 받을 때까지 1초 동안 연결 유지
            while time.time() < end:
                reply += robot.recv(65536)
    except OSError as e:
        raise SystemExit(f"로봇({ROBOT_IP})에 보내지 못함: {e}\n"
                         "확인할 것: 로봇 IP, 네트워크 케이블, 로봇 전원, 원격 제어 상태")
    return reply


def check_and_send(number, text):
    """빈칸을 검사하고, 모두 맞으면 로봇으로 보냄. .py 연습 파일이 부르는 함수"""
    data = json.loads(read("check_data.json"))[str(number)]
    ok, messages = check(text, data["items"])
    print("\n".join(messages))
    if not ok:
        raise SystemExit("아직 보내지 않음. 고쳐서 저장한 뒤 다시 실행")
    text = "\n".join(line for _, line in code_lines(text)) + "\n"      # 주석은 빼고 보냄
    if number == 9:                       # 그리퍼는 그리퍼 회사의 명령 모음과 함께 보냄
        text = "def gripper():\n" + read("rg2ft_library.script") + text + "end\n"
    if input("모두 맞음. 로봇 주변에 사람과 물체가 없으면 Enter (그만두려면 q): ").strip().lower() == "q":
        return
    send(text)
    input("보냄. 로봇을 멈추려면 Enter (다 움직였으면 Enter로 끝내기): ")
    send("stopj(2.0)\n")


def main():
    practices = json.loads(read("check_data.json"))
    print("  ".join(data["name"].replace("_practice", "") for data in practices.values()))
    choice = input("보낼 번호: ").strip()
    number = choice.rstrip("r")
    if number not in practices:
        raise SystemExit(f"없는 번호: {choice}")
    data = practices[number]
    if choice.endswith("r"):
        if input(f"{data['name']}: 쓴 내용을 지우고 처음 상태로 되돌리려면 y 입력 후 Enter: ").strip().lower() == "y":
            for kind in ("script", "py"):
                with open(os.path.join(FOLDER, f"{data['name']}.{kind}"), "w", encoding="utf-8", newline="\n") as f:
                    f.write(data[kind])
            print("처음 상태로 되돌림")
        return
    check_and_send(int(number), read(data["name"] + ".script"))


if __name__ == "__main__":
    main()
