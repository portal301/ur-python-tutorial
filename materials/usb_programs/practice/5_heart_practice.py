# 연습 5: 툴 끝점으로 하트 그리기
# 번호가 붙은 주석 아래에 코드를 한 줄씩 쓰고, 저장한 뒤 실행 버튼(▶)
from send_practice import check_and_send

script = """
def heart():
  home = [d2r(0), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  movej(home, a=1.0, v=0.6)
  sleep(1.0)
  p0 = get_target_tcp_pose()   # 지금 툴 끝점의 위치와 방향
  # ① 하트 크기 k 정하기. 0.003 ~ 0.005

  total = 10.0   # 그리는 시간(초). 10 ~ 20
  t = 0.0
  while (t <= total):
    u = 2*3.141593*(1 - cos(3.141593*t/total))   # 0부터 두 바퀴까지 커지는 각도
    s = sin(u)
    # ② 가로 이동량 dx 계산하기
    #    k, 16, s, s, s를 모두 곱하기. 곱하기는 *

    dy = k*(13*cos(u) - 5*cos(2*u) - 2*cos(3*u) - cos(4*u) - 5)   # 세로 이동량
    # ③ 다음 위치 pt 만들기
    #    pt = pose_trans(p0, p[가로, 세로, 0, 0, 0, 0])

    servoj(get_inverse_kin(pt, get_target_joint_positions()), t=0.008, lookahead_time=0.1, gain=300)
    # ④ 시간 t를 0.008초 늘리기

  end
  stopj(1.0)
  movej(home, a=1.0, v=0.4)
end

heart()
"""

check_and_send(5, script)
