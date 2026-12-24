# 연습 3: 같은 두 점을 다른 경로로 왕복
# 번호가 붙은 주석 아래에 코드를 한 줄씩 쓰고, 저장한 뒤 실행 버튼(▶)
from send_practice import check_and_send

script = """
def path_compare():
  # A와 B는 Base 각도만 다름 (-45도, 45도)
  qA = [d2r(-45), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  qB = [d2r(45), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  pA = get_forward_kin(qA)   # 관절 각도를 툴 끝점의 위치로 바꿈
  pB = get_forward_kin(qB)
  movej(qA, a=1.0, v=0.6)
  sleep(1.0)
  i = 0
  while (i < 2):
    # ① movej로 qB까지 이동. 속도 0.1 ~ 0.6

    sleep(1.0)
    # ② movej로 qA까지 되돌아오기

    sleep(1.0)
    # ③ movel로 pB까지 이동. 속도 0.05 ~ 0.2

    sleep(1.0)
    # ④ movel로 pA까지 되돌아오기

    sleep(1.0)
    i = i + 1
  end
end

path_compare()
"""

check_and_send(3, script)
