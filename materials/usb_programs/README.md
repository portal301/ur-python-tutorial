# 실습 프로그램 (USB · PC 전송)

| 폴더 | 내용 |
| --- | --- |
| [answer](answer) | 완성본(정답) 1~9번. 막히면 언제든 열어 봐도 됩니다. |
| [practice](practice) | 핵심 줄을 비워 둔 연습 파일 1~9번과, 검사하고 보내는 프로그램 |
| [tutorial](tutorial) | 연습 전에 한 줄씩 따라 쓰는 파일과, 로봇과 연결되는지 확인하는 코드 |

## 완성본 1~9번

`answer` 폴더에 번호마다 파일이 세 개 있습니다. `.script`는 로봇 스크립트, `.py`는 그 스크립트를 PC에서 보내는 파일, `.urp`는 티치펜던트에서 여는 파일입니다.

수업에서는 PC에서 보내는 방법을 씁니다. 티치펜던트에서 열려면 `answer` 폴더의 파일을 USB에 복사해 티치펜던트에서 `열기...` → USB → `.urp` 파일을 엽니다. 같은 이름의 `.script` 파일은 `.urp` 파일과 같은 폴더에 둡니다. PC에서 보낼 때는 같은 이름의 `.py` 파일을 VS Code에서 실행합니다.

| 프로그램 | 동작 |
| --- | --- |
| `1_go_home` | 실습 시작 자세로 이동 |
| `2_singularity` | 로봇 팔을 직선으로 펴다가 특이점에서 보호 정지 |
| `3_path_compare` | 같은 두 점을 MoveJ와 MoveL로 왕복 |
| `4_fixed_tip` | 툴 끝점을 한 점에 두고 로봇 팔만 회전 |
| `5_heart` | 툴 끝점이 공중에 하트 모양을 그림 |
| `6_freedrive_plane` | 프리드라이브를 30초 동안 켬. 로봇은 스스로 움직이지 않고, 사람이 손으로 밀면 앞뒤·좌우로만 움직이며 높이와 방향은 그대로임 |
| `7_cycle_time_A` | 블렌드 없이 사각형 3바퀴 |
| `8_cycle_time_B` | 블렌드 50 mm로 같은 사각형 3바퀴 |
| `9_gripper_rg2ft` | RG2-FT 그리퍼를 폭 20 mm로 닫고 2초 뒤 50 mm로 열기 |

## 처음부터 따라 쓰기

`tutorial` 폴더는 VS Code로 여는 실습 폴더입니다. 설치와 연결 확인 순서는 [Day1/day1_pc_script.pptx](../../Day1/day1_pc_script.pptx)에, 로봇 스크립트를 한 줄씩 쓰는 순서는 [pc_practice.pptx](../../pc_practice.pptx)에 있습니다.

- `hello.py`: 파이썬이 실행되는지 확인하는 한 줄짜리 코드
- `check_robot.py`: 로봇과 연결되는지 확인하는 코드. 로봇은 움직이지 않고 티치펜던트에 Hello 창만 뜹니다. `ROBOT_IP`를 따로 바꿔야 합니다.
- `my_robot.script`: 학생이 고치는 파일
- `send_my.py`: 숫자 범위와 `end` 개수를 검사하고 로봇으로 보내는 프로그램. `python send_my.py 3`은 3단계 완성본을 보냅니다. `ROBOT_IP`를 따로 바꿔야 합니다.
- `steps`: 1~5단계 완성본. 가상 로봇에서만 실행했습니다.

## 연습 파일

`practice` 폴더에는 핵심 줄을 비워 둔 파일이 1번부터 9번까지 있습니다. 비운 자리에는 무엇을 쓸지 적은 주석이 있고, 그 아래 빈 줄에 코드를 한 줄씩 씁니다. 같은 번호의 완성본은 `answer` 폴더에 있습니다. 수업에서 쓰는 화면은 [pc_practice.pptx](../../pc_practice.pptx)에 있습니다.

쓰는 방법은 두 가지이고 빈칸은 같습니다.

- 방법 1: `5_heart_practice.script`에 쓰고 저장한 뒤, `send_practice.py`를 열어 실행 버튼(▶)을 누르고 번호를 씁니다. VS Code에 URScript 확장을 설치하면 `.script` 파일의 명령이 색으로 구분되고 넣을 값이 설명됩니다.
- 방법 2: `5_heart_practice.py`의 `"""` 사이에 쓰고 저장한 뒤, 그 파일에서 바로 실행 버튼(▶)을 누릅니다.

| 번호 | 연습 파일 | 쓰는 내용 | 권장 시간 |
| --- | --- | --- | --- |
| 1 | `1_go_home_practice` | 시작 자세로 가는 `movej` | 5분 |
| 2 | `2_singularity_practice` | 시작 자세로 이동, 먼 점을 향한 `movel`. 로봇에서는 강사가 실행 | 10분 |
| 3 | `3_path_compare_practice` | `movej` 왕복과 `movel` 왕복 | 10분 |
| 4 | `4_fixed_tip_practice` | 기울이는 각도, 다음 위치, 시간 늘리기 | 10분 |
| 5 | `5_heart_practice` | 하트 크기, 가로 이동량, 다음 위치, 시간 늘리기 | 10분 |
| 6 | `6_freedrive_plane_practice` | 프리드라이브 켜기, 기다리기, 끄기 | 5분 |
| 7 | `7_cycle_time_A_practice` | 네 모서리로 가는 `movel` | 5분 |
| 8 | `8_cycle_time_B_practice` | 블렌드를 넣은 `movel` | 10분 |
| 9 | `9_gripper_rg2ft_practice` | 그리퍼 닫기, 기다리기, 열기 | 5분 |

- 로봇 IP는 `send_practice.py`의 `ROBOT_IP` 한 곳만 바꿉니다.
- 보내기 전에 빈칸을 검사합니다. 틀리거나 비어 있으면 알려 주고 보내지 않습니다. 검사는 로봇 없이도 됩니다.
- 모두 맞으면 Enter로 보냅니다. 보내지 않으려면 `q`를 입력합니다.
- 처음 상태로 되돌리려면 `send_practice.py`에서 `5r`처럼 번호 뒤에 `r`을 붙입니다. 그 번호의 `.script`와 `.py`가 함께 되돌아갑니다.
- `check_data.json`은 검사할 때, `rg2ft_library.script`는 9번을 보낼 때 쓰는 파일입니다. 고치지 않습니다.

## PC에서 보내기

화면과 함께 보는 순서는 [Day1/day1_pc_script.pptx](../../Day1/day1_pc_script.pptx)에 있습니다.

로봇과 같은 네트워크에 연결한 PC에서 `.py` 파일을 실행하면 로봇이 바로 움직입니다. `.py` 파일에는 같은 이름의 `.script`와 같은 로봇 스크립트와, 그것을 로봇으로 보내는 코드가 함께 들어 있습니다. PC에는 파이썬, VS Code, VS Code의 Python 확장이 필요합니다.

1. 실행할 `.py` 파일의 `ROBOT_IP`를 로봇 IP로 바꿉니다. 파일마다 따로 적혀 있습니다. VS Code의 Edit → Replace in Files로 폴더 전체를 한 번에 바꿀 수 있습니다.
2. 티치펜던트의 설정 → 시스템 → 원격 제어에서 `사용함`을 누릅니다. 처음 한 번만 합니다.
3. 첫 실행은 속도 슬라이더를 30%로 낮춘 뒤, 화면 위쪽의 `로컬`을 눌러 `원격 제어`로 바꿉니다. 원격 제어에서는 속도 슬라이더, 정지 버튼, 이동 탭이 잠깁니다. 경로를 확인했으면 `로컬 제어`로 되돌려 60%, 100%로 올리고 다시 `원격 제어`로 바꿉니다.
4. VS Code에서 `answer` 폴더를 열고 `5_heart.py` 같은 파일의 실행 버튼(▶)을 누릅니다. 아래쪽 터미널을 누르고, 주변에 사람과 물체가 없으면 Enter를 눌러 보냅니다. 움직이는 동안 Enter를 한 번 더 누르면 로봇이 멈춥니다. 위험할 때는 비상 정지 버튼을 누릅니다.

학생이 바꿔 볼 숫자는 다음과 같습니다. 범위는 가상 UR3e에서 실행해 본 값입니다.

| 파일 | 숫자 | 뜻 | 범위 |
| --- | --- | --- | --- |
| `5_heart.py` | `k` | 하트 크기 | 0.003 ~ 0.005 |
| `5_heart.py` | `total` | 그리는 시간(초) | 10 ~ 20 |
| `4_fixed_tip.py` | `tilt` | 기울이는 각도(°) | 10 ~ 25 |

`.py`를 고쳐도 `.script`와 `.urp`는 바뀌지 않습니다. 티치펜던트에서도 같은 값을 쓰려면 `.script`도 고칩니다. `.script`를 고쳐도 `.urp` 안에 저장된 내용은 바뀌지 않을 수 있으므로 티치펜던트에서 확인합니다.

## 실습별 근거와 참고 자료

`1`부터 `8`까지는 이 과정을 위해 새로 쓴 스크립트입니다. 쪽수는 [URScript 설명서(SW 5.16)](../../extra/References/scriptManual_SW5.16.pdf) PDF 파일의 쪽 번호입니다.

| 실습 | 만든 방법 | 근거와 참고 자료 |
| --- | --- | --- |
| 조그, 프리드라이브, 그리퍼, 두 점 왕복, 경로 비교 | 저장소에 있던 실습 | [티치펜던트 README](../teach_pendant/README.md) 실습 1~5 |
| 페이로드 확인 | 저장소에 있던 실습 | [Practice 3](../../Practice/03_payload/README.md), PolyScope 설명서 |
| `1_go_home`, `3_path_compare` | 새로 작성 | URScript 설명서 `movej`·`movel` 46쪽 |
| `2_singularity` | 새로 작성 | [Practice 2](../../Practice/02_singularity/README.md), PolyScope 설명서의 Freedrive 절 |
| `4_fixed_tip` | 새로 작성 | URScript 설명서 `servoj` 53쪽, `get_inverse_kin` 62쪽, `pose_trans` 91쪽 |
| `5_heart` | 새로 작성 | 위와 같음. 하트 수식은 [MathWorld의 Heart Curve](https://mathworld.wolfram.com/HeartCurve.html) |
| `6_freedrive_plane` | 새로 작성 | URScript 설명서 `freedrive_mode` 43쪽 |
| `7_cycle_time_A`, `8_cycle_time_B` | 새로 작성 | [Practice 4](../../Practice/04_cycle_time_blend/README.md) |
| `9_gripper_rg2ft` | 저장소 예제를 고침 | [gripper_example_rg2ft.script](../../extra/Session5_AI_robot/4_pick_and_place/scripts/gripper_example_rg2ft.script) |
| `.py` 파일의 보내는 코드 | 저장소 예제를 고침 | [외부 제어 강의 2](../../extra/Session1_ur_external_control/lecture2/README.md) |

## 주의

- PolyScope 5.26 가상 로봇(URSim)에서만 실행했습니다. 실제 로봇에서는 실행하지 않았으므로 강사가 속도 30%로 먼저 실행해 경로를 확인합니다.
- 툴과 책상 사이의 간격은 가상 로봇에서 확인할 수 없습니다. 실행 전에 책상 위를 비우고 툴 길이를 확인합니다.
- `9_gripper_rg2ft`는 RG2-FT 전용이고, 가상 로봇에서는 시작되는 것까지만 확인했습니다. 실행하면 TCP와 페이로드가 RG2-FT 기준으로 바뀝니다. 그리퍼가 다른 기종이면 그 그리퍼의 URCaps 명령으로 새로 만듭니다.
- `9_gripper_rg2ft.script`는 `.urp`에 넣어 쓰는 파일입니다. PC에서는 `9_gripper_rg2ft.py`로 보냅니다. `.py`는 옆 폴더의 `practice/rg2ft_library.script`를 읽으므로 `answer`와 `practice` 폴더를 함께 복사해야 실행됩니다.
- `9_gripper_rg2ft`의 앞부분 3,000줄쯤은 그리퍼 회사(OnRobot)의 명령 모음이고, 고칠 것은 `rg2ft_grip(폭 mm, 힘 N)`이 있는 마지막 세 줄뿐입니다. 이 명령 모음은 그리퍼 제어 상자의 주소를 `192.168.1.1`로 가정합니다. 교육장의 주소를 수업 전에 확인합니다.
- Pick & Place 프로그램은 없습니다. 교육장 그리퍼에 맞춰 만듭니다.
