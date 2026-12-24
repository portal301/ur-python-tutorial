# 연습 2: 팔을 펴서 특이점에서 멈추기
# 번호가 붙은 주석 아래에 코드를 한 줄씩 쓰고, 저장한 뒤 실행 버튼(▶)
from send_practice import check_and_send

script = """
def singularity_elbow():
  home = [d2r(0), d2r(-90), d2r(90), d2r(-90), d2r(-90), d2r(0)]
  # ① home으로 이동. movej 사용
  #    가속도 1.0, 속도 0.1 ~ 0.6

  sleep(1.0)
  p0 = get_forward_kin(home)   # home일 때 툴 끝점의 위치
  r = sqrt(p0[0]*p0[0] + p0[1]*p0[1])   # 베이스에서 툴 끝점까지의 거리
  # far: 같은 높이에서 바깥쪽으로 1 m 떨어진 위치. 로봇 팔이 닿지 않는 곳
  far = p[p0[0] + p0[0]/r, p0[1] + p0[1]/r, p0[2], p0[3], p0[4], p0[5]]
  # ② far를 향해 직선으로 이동. movel 사용
  #    가속도 0.3, 속도 0.05

end

singularity_elbow()
"""

check_and_send(2, script)
