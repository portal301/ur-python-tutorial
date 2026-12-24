# 연습 8: 블렌드 넣어 사각형 3바퀴
# 번호가 붙은 주석 아래에 코드를 한 줄씩 쓰고, 저장한 뒤 실행 버튼(▶)
from send_practice import check_and_send

script = """
def cycle_b():
  home = [d2r(0), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  movej(home, a=1.0, v=0.6)
  c = get_forward_kin(home)   # 사각형의 가운데 점
  # p1 ~ p4: 가운데에서 X, Y로 0.1 m씩 떨어진 네 모서리
  p1 = p[c[0]-0.1, c[1]-0.1, c[2], c[3], c[4], c[5]]
  p2 = p[c[0]+0.1, c[1]-0.1, c[2], c[3], c[4], c[5]]
  p3 = p[c[0]+0.1, c[1]+0.1, c[2], c[3], c[4], c[5]]
  p4 = p[c[0]-0.1, c[1]+0.1, c[2], c[3], c[4], c[5]]
  movel(p1, a=0.5, v=0.25)
  sleep(2.0)   # 시간을 재기 전 2초 멈춤
  i = 0
  while (i < 3):   # 3바퀴
    # ① movel로 p2까지 이동. 괄호 끝에 블렌드 반지름 r 넣기
    #    50 mm는 r=0.05 (단위 m)

    # ② p3까지 이동. r도 넣기

    # ③ p4까지 이동. r도 넣기

    # ④ p1으로 돌아오기. 정확히 도착해야 하므로 r 없이

    i = i + 1
  end
  sleep(2.0)
end

cycle_b()
"""

check_and_send(8, script)
