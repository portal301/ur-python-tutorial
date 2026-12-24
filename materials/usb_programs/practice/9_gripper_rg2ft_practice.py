# 연습 9: 그리퍼 닫고 열기
# 번호가 붙은 주석 아래에 코드를 한 줄씩 쓰고, 저장한 뒤 실행 버튼(▶)
from send_practice import check_and_send

script = """
# ① 그리퍼 닫기. rg2ft_grip(폭, 힘)
#    폭 20 mm, 힘 20 N

# ② 2초 기다리기

# ③ 그리퍼 열기. 폭 50 mm, 힘 20 N

"""

check_and_send(9, script)
