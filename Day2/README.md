# 2일차 목차

[과정 전체](../README.md) · 이전: [1일차 목차](../Day1/README.md) · 다음: [3일차 카메라로 물체를 찾아 집기](../Day3/README.md)

2일차는 그리퍼로 시작합니다. 실습 4~8에서 그리퍼, 블렌드, Pick & Place, 루프, 서브프로그램을 하고, 안전과 유지보수로 마칩니다. I/O 설정(모듈 10)은 연결할 센서와 램프가 없어 수업에서 뺐습니다.

- 수업: [day2_v2.pptx](day2_v2.pptx). 실습마다 「코드 설명 → 빈칸 채우기 → 티치펜던트에서 하기」 순서입니다.
- 실습 파일: [materials/practice_programs](../materials/practice_programs/README.md). 빈칸을 채워 `send.py`로 보냅니다.
- 움직임 미리 보기: [motion.html](motion.html). 내려받아 브라우저로 열면 실습 1~8과 나머지 동작을 볼 수 있습니다.

바탕 자료는 1일차와 같은 두 파일을 쓰고, 모듈 6에서 하나를 더 씁니다.

- 슬라이드: [materials/robot_intro/robot_intro.pptx](../materials/robot_intro/robot_intro.pptx) (16장, 내려받아 PowerPoint로 엽니다)
- 티치펜던트 README: [materials/teach_pendant/README.md](../materials/teach_pendant/README.md) (0~12절)
- URCaps 설명: [materials/gripper_urcaps/README.md](../materials/gripper_urcaps/README.md) (모듈 6)

모듈 실습을 빨리 끝낸 학생에게 줄 도전 과제는 [Practice](../Practice/README.md)에 있습니다. 2일차에 이어지는 것은 Practice 1, 3~8입니다. 아래 표에 있는 것은 모두 함께 합니다.

## 실습 순서

| 순서 | 할 일 | 학생이 하는 일 |
|---|---|---|
| 1 | 실습 4: 그리퍼 | 그리퍼를 닫고 연다. 처음 보는 함수를 알아내는 방법도 본다 |
| 2 | [TCP 비교와 측정](../Practice/01_tcp_check/README.md), 툴 끝점은 그대로 두고 로봇 팔만 기울이기 | 툴 길이를 넣기 전과 후를 비교한다 |
| 3 | 실습 5: 블렌드 | 모서리를 둥글게 지나가는 사각형을 만든다 |
| 4 | 실습 6: [Pick & Place](../materials/teach_pendant/README.md#9-미션-pick--place) | 물체를 집어 다른 곳에 옮긴다 |
| 5 | 실습 7: 루프, 실습 8: 서브프로그램 | 같은 동작을 되풀이하고, 이름을 붙여 부른다 |
| 6 | 손으로 밀되 높이는 고정, 수식으로 하트 그리기 | 로봇이 움직이는 것을 본다 |
| 7 | [힘 한계](../Practice/05_force_limit_stop/README.md)를 낮추면 어떻게 되는지 설명 | 설정 화면을 읽고, 값이 작으면 어디에서 멈출지 예상한다. 실제 설정은 바꾸지 않는다 |

빨리 끝낸 학생에게만: Pick & Place의 [도전 과제](../materials/teach_pendant/README.md#도전-과제), Practice 4의 팀 시합, Practice 6(저울 누르기), Practice 7(블록 쌓기). 프로그램을 더 만들어야 합니다.

| 모듈 | 다루는 내용 | 준비된 자료 |
|---|---|---|
| [6. 그리퍼 및 TCP 설정 실습](06_gripper_tcp/README.md) | 실습 4: 그리퍼 열고 닫기, TCP 비교와 측정 | 일부 |
| [7. 기본명령어 활용 실습](07_basic_commands_practice/README.md) | 실습 5, 6: 블렌드, Pick & Place | 있음 |
| [8. 고급명령어의 이해 및 활용 실습](08_advanced_commands/README.md) | 「고급」 목록의 명령 (루프, 서브프로그램) | 일부 (day2_v2.pptx) |
| [9. 안전 및 유지보수](09_safety_maintenance/README.md) | 안전 수칙, 보호 정지와 비상 정지 | 일부 |
| [10. I/O 설정](10_io_setup/README.md) | 디지털 입력·출력 | 수업에서 뺌 |

## 6. [그리퍼 및 TCP 설정 실습](06_gripper_tcp/README.md)

- 티치펜던트 README
  - [8. 그리퍼 열고 닫기](../materials/teach_pendant/README.md#8-그리퍼-열고-닫기)
  - [11. (참고) 설치 탭: TCP와 페이로드](../materials/teach_pendant/README.md#11-참고-설치-탭-tcp와-페이로드)
- URCaps 설명
  - [URCaps](../materials/gripper_urcaps/README.md#urcaps)
  - [URCaps 파일을 로봇에서 불러오는 방법](../materials/gripper_urcaps/README.md#urcaps-파일을-로봇에서-불러오는-방법)
- 도전 과제: [Practice 1. TCP를 틀리게 넣으면 펜 끝이 원을 그린다](../Practice/01_tcp_check/README.md), [Practice 3. 페이로드를 틀리게 넣으면](../Practice/03_payload/README.md)
- [3일차](../Day3/README.md)에 이어지는 것: [Practice 8. AI가 모양을 찾고 로봇이 집기](../Practice/08_ai_pick/README.md)

## 7. [기본명령어 활용 실습](07_basic_commands_practice/README.md)

- 티치펜던트 README
  - [9. 미션: Pick & Place](../materials/teach_pendant/README.md#9-미션-pick--place) — [도전 과제](../materials/teach_pendant/README.md#도전-과제) 포함
- 시간이 남으면: [Practice 4](../Practice/04_cycle_time_blend/README.md)의 기본
- 도전 과제: [Practice 4. 블렌드 반경으로 사이클 타임 줄이기 시합](../Practice/04_cycle_time_blend/README.md)의 팀 시합

## 8. [고급명령어의 이해 및 활용 실습](08_advanced_commands/README.md)

- 펜던트 실습은 [day2_v2.pptx](day2_v2.pptx)의 8번(루프와 기다림, 서브프로그램)으로 합니다. 과제를 만들 때 쓸 재료는 모듈 README에 적었습니다.
- 도전 과제: [Practice 4](../Practice/04_cycle_time_blend/README.md)의 Timer, [Practice 6. 저울을 정해진 힘으로 누르기](../Practice/06_force_press_scale/README.md), [Practice 7. 팔레타이징 템플릿으로 블록 쌓기](../Practice/07_palletizing/README.md)

## 9. [안전 및 유지보수](09_safety_maintenance/README.md)

- 티치펜던트 README
  - [0. 시작하기 전에: 안전 수칙](../materials/teach_pendant/README.md#0-시작하기-전에-안전-수칙)
  - [10. 로봇이 멈췄을 때](../materials/teach_pendant/README.md#10-로봇이-멈췄을-때)
- 슬라이드 13~14: 안전 수칙 다섯 가지, 비상 정지와 보호 정지
- 도전 과제: [Practice 5. 힘 한계를 낮추고 로봇이 멈추는 것 보기](../Practice/05_force_limit_stop/README.md)

## 10. [I/O 설정](10_io_setup/README.md) (수업에서 뺌)

- 티치펜던트 README [1.2 화면 위쪽 (헤더)](../materials/teach_pendant/README.md#12-화면-위쪽-헤더) 표의 「I/O」 줄
- 슬라이드 9: 컨트롤 박스의 입출력(I/O) 단자
- [io_control.script](../materials/scripts/io_control.script): 디지털 출력 2번을 켜고, 입력 2번이 켜질 때까지 기다린 뒤, 출력을 끈다
