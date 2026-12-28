# 심화 실습 스크립트를 로봇으로 보내는 프로그램
# 실행 버튼(▶)을 누르고 아래쪽 터미널에 입력
#   Enter    pick_mission_practice.script를 검사하고, 고칠 것이 없으면 보냄
#   f        전체 코드(pick_mission_full.script)를 보냄
# 로봇 IP는 materials/practice_programs/send.py의 ROBOT_IP를 그대로 씀
import os
import re
import sys

FOLDER = os.path.dirname(os.path.abspath(__file__))
PROGRAMS = os.path.normpath(os.path.join(FOLDER, "..", "..", "materials", "practice_programs"))
if not os.path.exists(os.path.join(PROGRAMS, "send.py")):
    raise SystemExit(f"{PROGRAMS} 폴더에 send.py가 없음. Day3와 materials 폴더를 같은 곳에 두기")
sys.path.insert(0, PROGRAMS)
import send as robot


def numbers(pattern, code):
    """code에서 pattern의 괄호 안에 있는 숫자들을 반환. 없거나 숫자가 아니면 빈 목록"""
    found = re.search(pattern, code)
    try:
        return [float(v) for v in found[1].split(",")] if found else []
    except ValueError:
        return []


def check(text):
    """보내기 전에 고칠 것의 목록을 반환"""
    code = "\n".join(line for _, line in robot.code_lines(text))
    problems = []
    for name in ("start_joints", "goal_joints"):
        angles = numbers(name + r"\s*=\s*deg\(\[(.*?)\]\)", code)
        if len(angles) != 6:
            problems.append(f"{name}: 각도 6개를 숫자로 쓰기")
        elif max(abs(a) for a in angles) < 7:      # 전부 0이거나, 라디안(최대 6.28)으로 쓴 경우
            problems.append(f"{name}: 처음 값(0)이거나 라디안으로 씀. 이동 탭에 보이는 각도(°)를 쓰기")
    back = numbers(r"\bback\s*=\s*(\S+)", code)
    if not back or not 0.05 <= back[0] <= 0.15:
        problems.append("back: 0.05 ~ 0.15 사이의 숫자로 쓰기. 단위는 m")
    for command in ("movej(", "movel(", "rg2ft_grip("):
        if code.count(command) < 2:      # 미션 8줄에는 셋 다 두 번 이상 들어감
            problems.append(f"3번 동작에 {command} ) 명령이 2개보다 적음. 빠진 동작이 있는지 보기")
    return problems


def main():
    choice = input("실습 파일을 보내려면 Enter, 전체 코드를 보내려면 f: ").strip().lower()
    if choice not in ("", "f"):
        raise SystemExit(f"없는 선택: {choice}")
    name = "pick_mission_full.script" if choice == "f" else "pick_mission_practice.script"
    with open(os.path.join(FOLDER, name), encoding="utf-8-sig") as f:
        text = f.read()
    problems = check(text)
    if problems:
        raise SystemExit("\n".join(problems) + "\n아직 보내지 않음. 고쳐서 저장한 뒤 다시 실행")
    if choice == "f":
        print("전체 코드의 각도는 예시 값. 실제 로봇이면 내 로봇에서 잰 값으로 바꿨는지 확인")
    text = robot.pack(text)
    if input("로봇 주변에 사람과 물체가 없으면 Enter (그만두려면 q): ").strip().lower() == "q":
        return
    robot.send(text)
    input("보냄. 로봇을 멈추려면 Enter (다 움직였으면 Enter로 끝내기): ")
    robot.send("stopj(2.0)\n")


if __name__ == "__main__":
    main()
