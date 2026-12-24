# 연습 6: 수평면 위에서만 손으로 밀기
# 번호가 붙은 주석 아래에 코드를 한 줄씩 쓰고, 저장한 뒤 실행 버튼(▶)
from send_practice import check_and_send

script = """
def freedrive_plane():
  home = [d2r(0), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  movej(home, a=1.0, v=0.6)
  sleep(1.0)
  # ① 프리드라이브 켜기
  #    freedrive_mode(freeAxes=[X, Y, Z, RX, RY, RZ])
  #    밀 수 있는 방향은 1, 고정할 방향은 0

  # ② 밀 수 있는 시간만큼 기다리기. 5 ~ 30초

  # ③ 프리드라이브 끄기. end_freedrive_mode()

end

freedrive_plane()
"""

check_and_send(6, script)
