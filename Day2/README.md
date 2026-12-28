# 2일차 목차

[과정 전체](../README.md) · 이전: [1일차 목차](../Day1/README.md) · 시간이 남으면: [3일차 카메라 실습](../Day3/README.md)

2일차에는 1일차에 배운 명령으로 물체를 옮기는 프로그램을 만들고, 고급명령어, 그리퍼와 TCP, I/O 설정, 안전과 유지보수를 다룹니다.

수업은 [day2_v2.pptx](day2_v2.pptx)로 하고, 로봇 스크립트 실습(연습 7~9)은 [pc_practice.pptx](../pc_practice.pptx)로 합니다.

바탕 자료는 1일차와 같은 두 파일을 쓰고, 모듈 8·9에서 두 파일을 더 씁니다.

- 슬라이드: [materials/robot_intro/robot_intro.pptx](../materials/robot_intro/robot_intro.pptx) (16장, 내려받아 PowerPoint로 엽니다)
- 티치펜던트 README: [materials/teach_pendant/README.md](../materials/teach_pendant/README.md) (0~12절)
- URCaps 설명: [materials/gripper_urcaps/README.md](../materials/gripper_urcaps/README.md) (모듈 8)
- I/O 예제: [materials/scripts/io_control.script](../materials/scripts/io_control.script) (모듈 9)

모듈 실습을 빨리 끝낸 학생에게 줄 도전 과제는 [Practice](../Practice/README.md)에 있습니다. 2일차에 이어지는 것은 실습 1, 3~8입니다. 아래 표에 있는 것은 모두 함께 합니다.

## 실습 순서

강사가 만들어 둔 프로그램을 실행하는 것부터 시작하고, 학생이 직접 만드는 프로그램은 미션 하나로 줄였습니다.

| 순서 | 실습 | 학생이 하는 일 | 프로그램 |
|---|---|---|---|
| 1 | [Practice 4: 사이클 타임](../Practice/04_cycle_time_blend/README.md)의 기본 | 프로그램 두 개를 실행하고 시간을 재서 비교한다 | 강사가 미리 만들어 둠 |
| 2 | [미션: Pick & Place](../materials/teach_pendant/README.md#9-미션-pick--place) | 물체를 집어 다른 곳에 옮긴다 | 학생이 만듦 |
| 3 | [Practice 1: TCP](../Practice/01_tcp_check/README.md)의 기본 | 화살표로 로봇 끝을 돌리며 펜 끝이 움직이는지 본다 | 없음 |
| 4 | [Practice 5: 힘 한계](../Practice/05_force_limit_stop/README.md) | 로봇이 스펀지에 닿아 멈추는 것을 본다 | 강사 시연 |
| 5 | [Practice 8: AI 집기](../Practice/08_ai_pick/README.md) | AI가 찾은 물체를 로봇이 집는 것을 본다 | 강사 시연 |

- 빨리 끝낸 학생에게만: 미션의 [도전 과제](../materials/teach_pendant/README.md#도전-과제), Practice 4의 팀 시합, Practice 6(저울 누르기), Practice 7(블록 쌓기). 프로그램을 더 만들어야 하는 실습들입니다.
- 모듈 7(고급명령어)과 모듈 9(I/O 설정)는 [day2_v2.pptx](day2_v2.pptx)의 티치펜던트 화면을 따라 합니다. 교육장 로봇에서는 아직 해 보지 않았습니다.

| 모듈 | 다루는 내용 | 준비된 자료 |
|---|---|---|
| [6. 기본명령어 활용 실습](06_basic_commands_practice/README.md) | 사이클 타임 비교, 미션 Pick & Place | 있음 |
| [7. 고급명령어의 이해 및 활용 실습](07_advanced_commands/README.md) | 「고급」 목록의 명령 (반복, 조건 등) | 일부 (day2_v2.pptx) |
| [8. 그리퍼 및 TCP 설정 실습](08_gripper_tcp/README.md) | 그리퍼 열고 닫기, URCaps, 설치 탭의 TCP와 페이로드 | 일부 |
| [9. I/O 설정](09_io_setup/README.md) | 디지털 입력·출력 | 일부 (day2_v2.pptx) |
| [10. 안전 및 유지보수](10_safety_maintenance/README.md) | 안전 수칙, 보호 정지와 비상 정지 | 일부 |

## 6. [기본명령어 활용 실습](06_basic_commands_practice/README.md)

- 티치펜던트 README
  - [9. 미션: Pick & Place](../materials/teach_pendant/README.md#9-미션-pick--place) — [도전 과제](../materials/teach_pendant/README.md#도전-과제) 포함
- 모두 함께: [실습 4](../Practice/04_cycle_time_blend/README.md)의 기본 (미션보다 먼저)
- 도전 과제: [실습 4. 블렌드 반경으로 사이클 타임 줄이기 시합](../Practice/04_cycle_time_blend/README.md)의 팀 시합

## 7. [고급명령어의 이해 및 활용 실습](07_advanced_commands/README.md)

- 펜던트 실습은 [day2_v2.pptx](day2_v2.pptx)의 7번(루프, 타이머, 조건)으로 합니다. 과제를 만들 때 쓸 재료는 모듈 README에 적었습니다.
- 도전 과제: [실습 4](../Practice/04_cycle_time_blend/README.md)의 Timer, [실습 6. 저울을 정해진 힘으로 누르기](../Practice/06_force_press_scale/README.md), [실습 7. 팔레타이징 템플릿으로 블록 쌓기](../Practice/07_palletizing/README.md)

## 8. [그리퍼 및 TCP 설정 실습](08_gripper_tcp/README.md)

- 티치펜던트 README
  - [8. 그리퍼 열고 닫기](../materials/teach_pendant/README.md#8-그리퍼-열고-닫기) — 실습 5는 1일차에 먼저 합니다
  - [11. (참고) 설치 탭: TCP와 페이로드](../materials/teach_pendant/README.md#11-참고-설치-탭-tcp와-페이로드)
- URCaps 설명
  - [URCaps](../materials/gripper_urcaps/README.md#urcaps)
  - [URCaps 파일을 로봇에서 불러오는 방법](../materials/gripper_urcaps/README.md#urcaps-파일을-로봇에서-불러오는-방법)
- 도전 과제: [실습 1. TCP를 틀리게 넣으면 펜 끝이 원을 그린다](../Practice/01_tcp_check/README.md), [실습 3. 페이로드를 틀리게 넣으면](../Practice/03_payload/README.md)
- 2일차 마지막 강사 시연: [실습 8. AI가 모양을 찾고 로봇이 집기](../Practice/08_ai_pick/README.md)

## 9. [I/O 설정](09_io_setup/README.md)

- 티치펜던트 README [1.2 화면 위쪽 (헤더)](../materials/teach_pendant/README.md#12-화면-위쪽-헤더) 표의 「I/O」 줄
- 슬라이드 9: 컨트롤 박스의 입출력(I/O) 단자
- [io_control.script](../materials/scripts/io_control.script): 디지털 출력 2번을 켜고, 입력 2번이 켜질 때까지 기다린 뒤, 출력을 끈다

## 10. [안전 및 유지보수](10_safety_maintenance/README.md)

- 티치펜던트 README
  - [0. 시작하기 전에: 안전 수칙](../materials/teach_pendant/README.md#0-시작하기-전에-안전-수칙)
  - [10. 로봇이 멈췄을 때](../materials/teach_pendant/README.md#10-로봇이-멈췄을-때)
- 슬라이드 13~14: 안전 수칙 다섯 가지, 비상 정지와 보호 정지
- 도전 과제: [실습 5. 힘 한계를 낮추고 로봇이 멈추는 것 보기](../Practice/05_force_limit_stop/README.md) (강사 시연)
