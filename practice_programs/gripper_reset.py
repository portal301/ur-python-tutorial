# 그리퍼(OnRobot RG2-FT)가 「동작 중」에서 멈춰 열리지도 닫히지도 않을 때, 그리퍼 전원만 껐다 켜는 프로그램
# 실행 버튼(▶)을 누르고, 아래쪽 터미널에 그리퍼 상태가 나온 뒤 Enter
#   로봇과 그리퍼 제어 상자(Compute Box)의 전원은 끄지 않음. 로봇을 움직이는 명령은 보내지 않음
#   먼저 로봇 프로그램을 멈추기. 그리퍼를 기다리며 서 있던 프로그램은 그리퍼가 풀리면 다음 동작으로 넘어갈 수 있음
#     티치펜던트의 프로그램은 정지(■), send.py로 보낸 동작은 send.py 터미널에서 Enter
#   로봇 프로그램이 돌고 있으면 보내지 않음. 로봇에 닿지 않아 확인하지 못하면 그렇다고 알려 주고 물어봄
#   그리퍼 제어 상자로 바로 보내므로 티치펜던트가 로컬이든 원격 제어든 상관없음
#   다시 켜질 때 손가락이 몇 mm 움직일 수 있음. 손가락 사이에 손을 넣지 않기
#   상태만 보려면 Enter 대신 q
import socket
import time
import xmlrpc.client

BOX_IP = "192.168.1.1"         # 그리퍼 제어 상자(Compute Box)의 IP 주소. 바꾸지 않았으면 192.168.1.1
ROBOT_IP = "192.168.1.104"     # 로봇의 IP 주소. 프로그램이 돌고 있는지 확인할 때만 씀

BOX_PORT = 41414               # 제어 상자가 명령을 받는 포트
DASHBOARD_PORT = 29999         # 로봇이 상태를 알려 주는 포트
WAIT = 20                      # 다시 켜진 뒤 정상이 될 때까지 기다리는 시간(초). 보통 3 ~ 4초


class Once(xmlrpc.client.Transport):
    """연결이 끊겨도 같은 명령을 다시 보내지 않음. 고치지 않으면 파이썬이 한 번 더 보냄"""

    def request(self, host, handler, request_body, verbose=False):
        return self.single_request(host, handler, request_body, verbose)


def box(timeout):
    socket.setdefaulttimeout(timeout)
    return xmlrpc.client.ServerProxy(f"http://{BOX_IP}:{BOX_PORT}/", transport=Once())


def state():
    """그리퍼 상태를 읽어 반환. 다시 켜지는 중이면 빈 값({})이 옴"""
    s = box(5).rg2ft_get_all_variables()
    return s if isinstance(s, dict) else {}


def show(s):
    if "busy" not in s:
        return "그리퍼 상태가 비어 있음. 켜지는 중이거나 그리퍼 케이블이 빠짐"
    yes = {True: "예", False: "아니오"}
    width = s.get("width")
    width = f"{width:.1f} mm" if isinstance(width, (int, float)) else "모름"
    return f"동작 중: {yes[bool(s['busy'])]}   물체 잡음: {yes[bool(s.get('grip_detected'))]}   폭: {width}"


def robot_running():
    """로봇 프로그램이 돌고 있으면 True, 멈춰 있으면 False, 로봇에 닿지 않으면 None"""
    answers = []
    try:
        with socket.create_connection((ROBOT_IP, DASHBOARD_PORT), timeout=4) as robot:
            robot.settimeout(4)
            lines = robot.makefile("rb")
            lines.readline()                      # 접속하면 먼저 오는 인사말
            for question in (b"running\n", b"programState\n"):
                robot.sendall(question)
                answers.append(lines.readline().decode(errors="replace").strip())
    except OSError:
        return None
    if not all(answers):
        return None
    # send.py로 보낸 동작은 running만 true가 되고, 티치펜던트의 프로그램은 둘 다 바뀜
    return answers[0].lower().endswith("true") or answers[1].startswith("PLAYING")


def main():
    try:
        before = state()
    except Exception as e:      # 제어 상자에 닿지 않거나, 제어 상자가 RG2-FT 상태를 모름
        raise SystemExit(f"그리퍼 제어 상자({BOX_IP})에서 상태를 읽지 못함: {e}\n"
                         "제어 상자의 전원과 랜 케이블, 이 파일의 BOX_IP 확인")
    print("지금  ", show(before))
    running = robot_running()
    if running:
        raise SystemExit("로봇 프로그램이 돌고 있어서 보내지 않음. 멈춘 뒤 다시 실행\n"
                         "티치펜던트의 프로그램은 정지(■), send.py로 보낸 동작은 send.py 터미널에서 Enter")
    if running is None:
        print(f"로봇({ROBOT_IP})에 닿지 않아 프로그램이 돌고 있는지 확인하지 못함. 멈춰 있는지 직접 확인")
    if input("로봇이 멈춰 있는 것을 확인했고 그리퍼 전원을 껐다 켜려면 Enter (상태만 보고 끝내려면 q): ").strip():
        print("보내지 않음")      # 아무것도 쓰지 않은 Enter일 때만 보냄
        return
    again = robot_running()       # 기다리는 사이에 누가 프로그램을 시작했을 수 있어 보내기 직전에 한 번 더 확인
    if again or (again is None and running is not None):
        raise SystemExit("그 사이에 로봇 프로그램이 시작되었거나 로봇에 닿지 않아 보내지 않음. 로봇을 확인한 뒤 다시 실행")
    try:
        answer = box(25).cb_reset_tool_power()
    except xmlrpc.client.Fault as e:      # 제어 상자가 오류로 답함. 명령을 했는지는 알 수 없음
        raise SystemExit(f"제어 상자가 오류로 답함: {e.faultString}\n"
                         "다시 보내지 않음. 이 프로그램을 다시 실행하면 지금 상태가 나옴")
    except Exception as e:      # 받았는지 알 수 없으므로 다시 보내지 않음
        print(f"명령의 답을 받지 못함: {e}\n받았을 수도 있으므로 다시 보내지 않고 상태만 확인")
    else:
        print("보냄. 그리퍼가 다시 켜지는 중" if answer == 0 else f"보냄. 제어 상자의 답이 0이 아님: {answer}")
    time.sleep(2.0)               # 전원이 꺼졌다 켜지는 동안
    end = time.time() + WAIT
    after = {}
    while time.time() < end:
        time.sleep(1.0)
        try:
            after = state()
        except Exception:       # 다시 켜지는 동안에는 답이 없거나 깨져서 올 수 있음
            after = {}
        if "busy" in after and not after["busy"]:
            print("지금  ", show(after))
            print("정상으로 돌아옴")
            return
    print("지금  ", show(after))
    print(f"{WAIT}초를 기다려도 풀리지 않음. 그리퍼 케이블이 끝까지 꽂혀 있는지 확인한 뒤 다시 실행")


if __name__ == "__main__":
    main()
