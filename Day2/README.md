# 2일차 목차

[과정 전체](../README.md) · 이전: [1일차 목차](../Day1/README.md)

2일차에는 1일차에 배운 명령으로 물체를 옮기는 프로그램을 만들고, 고급명령어, 그리퍼와 TCP, I/O 설정, 안전과 유지보수를 다룹니다.

자료는 1일차와 같은 두 파일을 쓰고, 모듈 8·9에서 두 파일을 더 씁니다.

- 슬라이드: [materials/robot_intro/robot_intro.pptx](../materials/robot_intro/robot_intro.pptx) (16장, 내려받아 PowerPoint로 엽니다)
- 티치펜던트 README: [materials/teach_pendant/README.md](../materials/teach_pendant/README.md) (0~12절)
- URCaps 설명: [materials/gripper_urcaps/README.md](../materials/gripper_urcaps/README.md) (모듈 8)
- I/O 예제: [materials/scripts/io_control.script](../materials/scripts/io_control.script) (모듈 9)

모듈 실습을 빨리 끝낸 학생에게 줄 도전 과제는 [Practice](../Practice/README.md)에 있습니다. 2일차에 이어지는 것은 실습 1, 3~8입니다.

| 모듈 | 다루는 내용 | 준비된 자료 |
|---|---|---|
| [6. 기본명령어 활용 실습](06_basic_commands_practice/README.md) | 두 점 왕복, 미션 Pick & Place | 있음 |
| [7. 고급명령어의 이해 및 활용 실습](07_advanced_commands/README.md) | 「고급」 목록의 명령 (반복, 조건 등) | 없음 (새로 만듦) |
| [8. 그리퍼 및 TCP 설정 실습](08_gripper_tcp/README.md) | 그리퍼 열고 닫기, URCaps, 설치 탭의 TCP와 페이로드 | 일부 |
| [9. I/O 설정](09_io_setup/README.md) | 디지털 입력·출력 | 거의 없음 |
| [10. 안전 및 유지보수](10_safety_maintenance/README.md) | 안전 수칙, 보호 정지와 비상 정지 | 일부 |

## 6. [기본명령어 활용 실습](06_basic_commands_practice/README.md)

- 티치펜던트 README
  - [실습 3: 두 점 왕복](../materials/teach_pendant/README.md#실습-3-두-점-왕복)
  - [9. 미션: Pick & Place](../materials/teach_pendant/README.md#9-미션-pick--place) — [도전 과제](../materials/teach_pendant/README.md#도전-과제) 포함
- 도전 과제: [실습 4. 블렌드 반경으로 사이클 타임 줄이기 시합](../Practice/04_cycle_time_blend/README.md)의 팀 시합

## 7. [고급명령어의 이해 및 활용 실습](07_advanced_commands/README.md)

- 펜던트 실습 자료가 없습니다. 과제를 만들 때 쓸 재료는 모듈 README에 적었습니다.
- 도전 과제: [실습 4](../Practice/04_cycle_time_blend/README.md)의 Timer, [실습 6. 저울을 정해진 힘으로 누르기](../Practice/06_force_press_scale/README.md), [실습 7. 팔레타이징 템플릿으로 블록 쌓기](../Practice/07_palletizing/README.md)

## 8. [그리퍼 및 TCP 설정 실습](08_gripper_tcp/README.md)

- 티치펜던트 README
  - [8. 그리퍼 열고 닫기](../materials/teach_pendant/README.md#8-그리퍼-열고-닫기) — 실습 5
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
