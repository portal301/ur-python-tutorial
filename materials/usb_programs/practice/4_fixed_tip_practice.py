# 연습 4: 툴 끝점은 그대로, 팔만 기울이기
# 번호가 붙은 주석 아래에 코드를 한 줄씩 쓰고, 저장한 뒤 실행 버튼(▶)
from send_practice import check_and_send

script = """
def fixed_tip():
  home = [d2r(0), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  movej(home, a=1.0, v=0.6)
  sleep(1.0)
  p0 = get_target_tcp_pose()   # 지금 툴 끝점의 위치와 방향
  # ① 기울이는 각도 tilt 정하기. 10 ~ 25

  total = 16.0   # 움직이는 시간(초)
  t = 0.0
  while (t < total):
    amp = d2r(tilt)
    if (t < 2.0):   # 처음 2초는 천천히 기울임
      amp = d2r(tilt) * (1 - cos(t/2.0*3.141593))/2
    elif (t > total - 2.0):   # 마지막 2초는 천천히 되돌림
      amp = d2r(tilt) * (1 - cos((total - t)/2.0*3.141593))/2
    end
    w = 2*3.141593*t/6.0   # 6초에 한 바퀴 도는 각도
    rx = amp*cos(w)
    ry = amp*sin(w)
    # ② 다음 위치 pt 만들기
    #    pt = pose_trans(p0, p[X, Y, Z, 방향 세 개])
    #    위치 X, Y, Z는 0, 방향은 rx, ry, 0

    servoj(get_inverse_kin(pt, get_target_joint_positions()), t=0.008, lookahead_time=0.1, gain=300)
    # ③ 시간 t를 0.008초 늘리기

  end
  stopj(1.0)
  movej(home, a=1.0, v=0.4)
end

fixed_tip()
"""

check_and_send(4, script)
