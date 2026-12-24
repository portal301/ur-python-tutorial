# 연습 1: 시작 자세로 이동
# 번호가 붙은 주석 아래에 코드를 한 줄씩 쓰고, 저장한 뒤 실행 버튼(▶)
from send_practice import check_and_send

script = """
def go_home():
  home = [d2r(0), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]   # 관절 6개의 각도
  # ① home으로 이동. movej(도착 자세, a=가속도, v=속도)
  #    가속도 1.0, 속도 0.1 ~ 0.5

end

go_home()
"""

check_and_send(1, script)
