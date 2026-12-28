# 1일차 목차

[과정 전체](../README.md) · 다음: [2일차 목차](../Day2/README.md)

1일차에는 협동로봇이 어떤 로봇인지 알고, 로봇을 직접 움직여 보며 익숙해집니다. 실습은 모두 티치펜던트로 하고, 코드는 2일차에 씁니다.

수업은 [day1_v2.pptx](day1_v2.pptx)로 합니다. 실습 1~3을 티치펜던트로 하고, 2일차에 같은 번호의 실습을 코드로 다시 합니다.

아래 두 파일은 바탕 자료입니다.

- 슬라이드: [materials/robot_intro/robot_intro.pptx](../materials/robot_intro/robot_intro.pptx) (16장, 내려받아 PowerPoint로 엽니다)
- 티치펜던트 README: [materials/teach_pendant/README.md](../materials/teach_pendant/README.md) (0~12절)

모듈 실습을 빨리 끝낸 학생에게 줄 도전 과제는 [Practice](../Practice/README.md)에 있습니다. 1일차에 이어지는 것은 Practice 2(특이점)입니다.

## 실습 순서

PPT에 나오는 순서입니다. 번호가 붙은 「실습」은 PPT의 실습 번호이고, 바탕 자료인 티치펜던트 README의 번호와는 다릅니다.

| 순서 | 할 일 | 학생이 하는 일 |
|---|---|---|
| 1 | [안전 수칙](../materials/teach_pendant/README.md#0-시작하기-전에-안전-수칙)과 [로봇 켜기](../materials/teach_pendant/README.md#2-로봇-켜기) | 비상 정지 버튼 위치를 확인하고 로봇을 켠다 |
| 2 | [조그](../materials/teach_pendant/README.md#실습-1-조그로-움직여-보기)와 [프리드라이브](../materials/teach_pendant/README.md#실습-2-프리드라이브로-옮기기) | 화살표와 손으로 로봇을 움직인다 |
| 3 | 강사 시연 21: [특이점](../Practice/02_singularity/README.md) | 보호 정지가 뜨는 것과 푸는 방법 두 가지를 본다 |
| 4 | 실습 1: 시작 자세로 이동 | 손과 화살표로 움직인 뒤 시작 자세로 되돌리고, 같은 동작을 프로그램으로 만든다 |
| 5 | 실습 2: 위로, 옆으로 옮기기 | MoveL과 기다림을 넣는다 |
| 6 | 실습 3: [두 점 왕복](../materials/teach_pendant/README.md#실습-3-두-점-왕복), [MoveJ와 MoveL 비교](../materials/teach_pendant/README.md#실습-4-경로-비교) | 두 점을 저장해 왕복하고 지나가는 길을 비교한다 |

강사 시연 21은 강사 PC에서 [send.py](../materials/practice_programs/README.md)로 보냅니다. 연결 방법은 [day2_pc_script.pptx](../Day2/day2_pc_script.pptx)에 있습니다.

| 모듈 | 다루는 내용 | 준비된 자료 |
|---|---|---|
| [1. 협동로봇의 이해](01_cobot_intro/README.md) | 로봇의 종류, 산업용 로봇과 협동로봇 | 있음 |
| [2. 로봇 하드웨어의 이해](02_robot_hardware/README.md) | 로봇 사양, 로봇 암·컨트롤 박스·티치펜던트, 관절 6개 | 있음 |
| [3. 전용 소프트웨어 사용법의 이해](03_polyscope_software/README.md) | PolyScope 화면, 로봇 켜기·끄기 | 있음 |
| [4. 직접교시 및 조그 기능 실습](04_jog_freedrive/README.md) | 조그, 프리드라이브, 조인트와 포즈 | 있음 |
| [5. 기본명령어의 이해](05_basic_commands/README.md) | 이동·웨이포인트·기다림 명령, MoveJ와 MoveL | 일부 |

## 1. [협동로봇의 이해](01_cobot_intro/README.md)

- 슬라이드 3~7: 로봇은 하는 일에 따라 세 가지로 나뉜다, 모바일 로봇, 휴머노이드의 팔도 매니퓰레이터, 산업용 로봇과 협동로봇 비교, 협동로봇이 하는 일

## 2. [로봇 하드웨어의 이해](02_robot_hardware/README.md)

- 슬라이드 8~10: 로봇 사양, 로봇 시스템의 세 부분, 관절 6개
- 티치펜던트 README [1.1 버튼](../materials/teach_pendant/README.md#11-버튼)

## 3. [전용 소프트웨어 사용법의 이해](03_polyscope_software/README.md)

- 티치펜던트 README
  - [1.2 화면 위쪽 (헤더)](../materials/teach_pendant/README.md#12-화면-위쪽-헤더)
  - [1.3 화면 아래쪽 (푸터)](../materials/teach_pendant/README.md#13-화면-아래쪽-푸터)
  - [2. 로봇 켜기](../materials/teach_pendant/README.md#2-로봇-켜기)
  - [3. 로컬 제어인지 확인하기](../materials/teach_pendant/README.md#3-로컬-제어인지-확인하기)
  - [12. 로봇 끄기](../materials/teach_pendant/README.md#12-로봇-끄기)

## 4. [직접교시 및 조그 기능 실습](04_jog_freedrive/README.md)

- 티치펜던트 README
  - [4. 이동 탭으로 로봇 움직이기 (조그)](../materials/teach_pendant/README.md#4-이동-탭으로-로봇-움직이기-조그)
  - [5. 손으로 직접 움직이기 (프리드라이브)](../materials/teach_pendant/README.md#5-손으로-직접-움직이기-프리드라이브)
- 슬라이드 11~12: 조인트와 포즈, TCP, 값이 6개인 이유
- 이어서: 강사 시연 21 [Practice 2. 특이점](../Practice/02_singularity/README.md)

## 5. [기본명령어의 이해](05_basic_commands/README.md)

- 티치펜던트 README
  - [6. 첫 프로그램: 두 점 왕복하기](../materials/teach_pendant/README.md#6-첫-프로그램-두-점-왕복하기)
  - [7. MoveJ와 MoveL 비교하기](../materials/teach_pendant/README.md#7-movej와-movel-비교하기)
- 같은 동작을 코드로 쓰는 것은 2일차의 [실습 1~3](../materials/practice_programs/README.md#실습)입니다.
