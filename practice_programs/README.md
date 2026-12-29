# 로봇 스크립트 실습

이 폴더를 통째로 PC에 복사하고 VS Code로 엽니다. 어디에 복사해도 실행됩니다. 실습 1 ~ 8 모두 이 폴더와 `send.py` 하나만 씁니다. 빈칸 없는 전체 코드는 이 폴더에 없고, 강사용 [answer](../answer) 폴더에 따로 있습니다.

| 폴더 · 파일 | 내용 |
| --- | --- |
| [practice](practice) | 학생이 고치는 실습 파일 1~8번. 핵심 줄이 비어 있습니다. |
| [send.py](send.py) | 빈칸을 검사하고 로봇으로 보내는 프로그램 |
| [gripper_reset.py](gripper_reset.py) | 그리퍼(RG2-FT)가 「동작 중」에서 멈춰 열리지도 닫히지도 않을 때 그리퍼 전원만 껐다 켜는 프로그램. 로봇 프로그램을 멈춘 뒤에 씁니다. |
| [demo](demo) | 특이점, 하트 그리기, 블록 탑 쌓기처럼 보여 주는 동작 5개 |
| [library](library) | `send.py`가 쓰는 파일. 고치지 않습니다. |

## 보내는 방법

설치와 네트워크 연결은 [Day1/day1_pc_script.pptx](../Day1/day1_pc_script.pptx)에 있습니다.

1. `send.py`의 `ROBOT_IP`를 로봇의 IP 주소로 바꾸고 저장합니다. 처음 한 번만 합니다. 내 PC의 가상 로봇(URSim)으로 보낼 때는 `"127.0.0.1"`을 씁니다.
2. 실습 파일의 빈칸을 채우고 저장합니다(Ctrl + S).
3. 속도 슬라이더를 30%로 낮춘 뒤 티치펜던트를 `원격 제어`로 바꿉니다. 원격 제어에서는 속도 슬라이더와 정지 버튼이 잠깁니다.
4. `send.py`를 열어 실행 버튼(▶)을 누르고, 아래쪽 터미널에 번호를 씁니다.
5. 빈칸이 모두 「맞음」이면 주변에 사람과 물체가 없는지 확인하고 Enter를 누릅니다. 아무것도 쓰지 않은 Enter일 때만 보냅니다. 검사만 하려면 `q`를 쓰고 Enter를 누릅니다.
6. 「보냄」이 나온 뒤 Enter를 한 번 더 누르면 로봇에 멈추라는 명령(`stopj`)을 보냅니다. 위험할 때는 비상 정지 버튼을 누릅니다.
7. 다음 조와 교대하기 전에 동작이 끝난 것을 보고 Enter를 눌러 `send.py`를 끝냅니다. 그대로 두면 나중에 누른 Enter가 다음 조의 로봇을 멈춥니다.

| 번호 | 하는 일 |
| --- | --- |
| `0` | 연결 확인. 묻지 않고 바로 보냅니다. 티치펜던트에 Hello 창만 뜨고 로봇은 움직이지 않습니다. |
| `1` ~ `8` | 실습 파일을 검사하고 보냅니다. 틀리거나 비어 있으면 알려 주고 보내지 않습니다. |
| `1f` ~ `8f` | 강사용. `answer` 폴더의 전체 코드를 보냅니다. 빈칸 검사는 하지 않습니다. `practice_programs`와 `answer`가 나란히 있는 PC에서만 됩니다. |
| `1r` ~ `8r` | 실습 파일을 처음 상태로 되돌립니다. 쓴 내용은 지워집니다. |
| `heart` 등 이름 | [demo](demo) 폴더의 파일을 보냅니다. |

「보내지 못함: timed out」은 `ROBOT_IP`에 적은 주소에 로봇이 없다는 뜻입니다. 실제 로봇이면 IP 주소, 랜 케이블, 전원을 확인하고, URSim이면 `ROBOT_IP`가 `"127.0.0.1"`인지 확인합니다.

「보냈지만 로봇의 답이 끊김」은 스크립트를 보내는 중이나 보낸 뒤에 로봇과 연결이 끊겼다는 뜻입니다. 로봇이 이미 받아서 움직이고 있을 수 있으므로 다시 보내지 말고 로봇과 티치펜던트의 창을 먼저 봅니다.

「맞음」은 빈칸의 명령과 숫자가 정해 둔 범위 안에 있다는 뜻입니다. 지나가는 길에 물체가 없는지는 검사하지 않습니다. 실습 7의 횟수는 1 ~ 5를 모두 「맞음」으로 표시합니다.

## 실습

코드 설명과 빈칸 채우기 화면은 실습 1~3이 [Day1/day1_v2.pptx](../Day1/day1_v2.pptx), 실습 4~8이 [Day2/day2_v2.pptx](../Day2/day2_v2.pptx)에 있습니다. 실습 4~8은 「코드 설명 → 빈칸 채우기 → 티치펜던트에서 하기」 순서이고, 실습 1~3은 티치펜던트로 먼저 만든 뒤 코드로 씁니다. 움직임은 [Day2/motion.html](../Day2/motion.html)에서 같은 번호로 미리 볼 수 있습니다.

| 번호 | 실습 | 쓰는 내용 | 일차 |
| --- | --- | --- | --- |
| 1 | `1_go_home` 시작 자세로 이동 | `movej` | 1 |
| 2 | `2_up_side` 위로, 옆으로 옮기기 | `movel`, `sleep` | 1 |
| 3 | `3_path_compare` 같은 두 점을 두 방법으로 왕복 | `movej`와 `movel` | 1 |
| 4 | `4_gripper` 그리퍼 닫고 열기 (RG2-FT 전용) | `rg2ft_grip` | 2 |
| 5 | `5_blend` 모서리를 둥글게 지나는 사각형 | 블렌드 반지름 `r` | 2 |
| 6 | `6_pick_place` 물체 옮기기 (RG2-FT 전용) | `movej`, `movel`, `rg2ft_grip` | 2 |
| 7 | `7_loop` 왕복하고 10초 쉬기를 3번 | `while`, `sleep` | 2 |
| 8 | `8_subprogram` 같은 동작을 두 곳에서 부르기 | `down_up()` | 2 |

## 이름으로 보내는 동작

| 이름 | 동작 | 바꿔 볼 숫자 |
| --- | --- | --- |
| `singularity` | 팔을 직선으로 펴다가 특이점에서 보호 정지 | 없음 |
| `freedrive_plane` | 30초 동안 손으로 밀 수 있음. 높이는 고정 | 없음 |
| `fixed_tip` | 툴 끝점을 한 점에 두고 팔만 기울임 | `tilt` 10 ~ 25 |
| `heart` | 공중에 하트를 그림 | `k` 0.003 ~ 0.005, `total` 10 ~ 20 |
| `block_tower` | 한 줄로 놓인 블록 3개를 차례로 집어 한곳에 쌓음. 그리퍼를 씀 | `block_h` 블록 높이(m), `count` 2 ~ 3 |

`singularity`는 1일차에, 나머지는 2일차에 보여 줍니다. `singularity`는 팔이 닿지 않는 곳을 목표로 보내므로, 수업에서는 [Day2/motion.html](../Day2/motion.html)의 「특이점」으로 설명하고 실제 로봇으로는 강사가 미리 확인한 경우에만 보여 줍니다. `singularity`로 로봇이 멈춘 뒤 푸는 방법은 [Day1/day1_v2.pptx](../Day1/day1_v2.pptx)의 「특이점 푸는 방법」 두 장에 있습니다.

## 근거와 참고 자료

쪽수는 [URScript 설명서(SW 5.16)](../extra/References/scriptManual_SW5.16.pdf) PDF 파일의 쪽 번호입니다.

| 파일 | 근거 |
| --- | --- |
| `1_go_home`, `2_up_side`, `3_path_compare` | `movej`·`movel` 46쪽 |
| `5_blend` | [Practice 4](../Practice/04_cycle_time_blend/README.md) |
| `4_gripper`, `6_pick_place`, `block_tower` | [gripper_example_rg2ft.script](../extra/Session5_AI_robot/4_pick_and_place/scripts/gripper_example_rg2ft.script) |
| `singularity` | [Practice 2](../Practice/02_singularity/README.md) |
| `freedrive_plane` | `freedrive_mode` 43쪽 |
| `fixed_tip`, `heart` | `servoj` 53쪽, `get_inverse_kin` 62쪽, `pose_trans` 91쪽. 하트 수식은 [MathWorld의 Heart Curve](https://mathworld.wolfram.com/HeartCurve.html) |
| `send.py` | [외부 제어 강의 2](../extra/Session1_ur_external_control/lecture2/README.md) |

## 주의

- PolyScope 5.26 가상 로봇(URSim)의 UR3e에서만 실행했습니다. 실제 로봇에서는 강사가 속도 30%로 먼저 실행해 경로를 확인합니다.
- 가상 로봇에는 그리퍼가 없습니다. `ROBOT_IP`가 `"127.0.0.1"`이면 `send.py`가 그리퍼 명령을 1초 기다림으로 바꿔 보냅니다. 실제 그리퍼로는 아직 확인하지 않았습니다.
- `library/rg2ft_library.script`는 그리퍼 회사(OnRobot)의 명령 모음입니다. 그리퍼 제어 상자의 주소를 `192.168.1.1`로 가정하고, 실행하면 TCP(Z 233.6 mm)와 페이로드(1.21 kg), 툴 통신과 전압이 RG2-FT 기준으로 바뀝니다. `ROBOT_IP`를 바꿔도 이 값은 그대로이므로, 교육장 장비와 맞는지 확인한 뒤에 실습 4, 6을 보냅니다. 그리퍼가 연결되지 않으면 약 40초 뒤 오류 창이 뜹니다.
- `6_pick_place`의 위치는 시작 자세에서 옆으로 120 mm, 아래로 50 mm인 예시이고 책상 높이를 모르고 정한 값입니다. 툴 길이가 233.6 mm이면 집는 높이는 베이스 바닥에서 약 20 mm입니다(계산값). 손가락 끝과 책상이 닿지 않는지 먼저 재고, 처음에는 물체 없이 실행합니다. `8_subprogram`도 시작 자세에서 아래로 50 mm 내려갑니다.
- `8_subprogram`에는 시작 자세로 가는 줄이 없습니다. 실습 1을 먼저 보내 시작 자세로 옮긴 뒤 보냅니다.
