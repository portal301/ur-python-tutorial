# 1일차 목차

[과정 전체](../README.md) · 다음: [2일차 목차](../Day2/README.md)

1일차에는 협동로봇이 어떤 로봇인지 알고, 로봇을 직접 움직여 보며 익숙해집니다. 프로그램은 두 점 왕복 하나만 만들고, 그 뒤에는 VS Code에서 로봇 스크립트를 써서 PC에서 보냅니다.

수업은 [day1_v2.pptx](day1_v2.pptx)로 하고, 파이썬과 VS Code 설치부터 네트워크 연결, PC에서 로봇으로 스크립트를 보내는 순서까지는 [day1_pc_script.pptx](day1_pc_script.pptx)를 봅니다. 로봇 스크립트를 쓰는 실습(한 줄씩 따라 쓰기, 연습 1~6)은 [pc_practice.pptx](../pc_practice.pptx)로 합니다.

아래 두 파일은 바탕 자료입니다.

- 슬라이드: [materials/robot_intro/robot_intro.pptx](../materials/robot_intro/robot_intro.pptx) (16장, 내려받아 PowerPoint로 엽니다)
- 티치펜던트 README: [materials/teach_pendant/README.md](../materials/teach_pendant/README.md) (0~12절)

모듈 실습을 빨리 끝낸 학생에게 줄 도전 과제는 [Practice](../Practice/README.md)에 있습니다. 1일차에 이어지는 것은 실습 2입니다. 실습 2의 「기본」은 모두 함께 합니다.

## 실습 순서

손과 화살표로 움직이기, 티치펜던트에서 프로그램 만들기, PC에서 로봇 스크립트 보내기 순서로 합니다. 실습 번호는 티치펜던트 README의 번호 그대로라서 순서대로 이어지지 않습니다.

| 순서 | 실습 | 학생이 하는 일 | 프로그램 |
|---|---|---|---|
| 1 | [안전 수칙](../materials/teach_pendant/README.md#0-시작하기-전에-안전-수칙)과 [로봇 켜기](../materials/teach_pendant/README.md#2-로봇-켜기) | 비상 정지 버튼 위치를 확인하고 로봇을 켠다 | 없음 |
| 2 | [실습 1: 조그로 움직여 보기](../materials/teach_pendant/README.md#실습-1-조그로-움직여-보기) | 화살표를 눌러 관절과 툴 끝점을 움직인다 | 없음 |
| 3 | [실습 2: 프리드라이브로 옮기기](../materials/teach_pendant/README.md#실습-2-프리드라이브로-옮기기) | 로봇을 손으로 밀어 물체 위까지 옮긴다 | 없음 |
| 4 | [실습 5: 그리퍼 동작 확인](../materials/teach_pendant/README.md#실습-5-그리퍼-동작-확인) | 강사 시연. 그리퍼로 물체를 잡고 놓는 것을 본다 | `9_gripper_rg2ft` |
| 5 | [실습 3: 두 점 왕복](../materials/teach_pendant/README.md#실습-3-두-점-왕복) | 티치펜던트에서 위치 두 개를 기억시켜 로봇이 왕복하게 한다 | 학생이 만듦 |
| 6 | [실습 4: 경로 비교](../materials/teach_pendant/README.md#실습-4-경로-비교) | 5번 프로그램의 MoveJ를 MoveL로 바꿔 경로를 비교한다 | 5번 것을 고침 |
| 7 | [로봇 스크립트 보내기](../materials/usb_programs/README.md) | 한 줄씩 따라 쓴 뒤, 연습 파일의 빈칸을 채워 PC에서 로봇에 보낸다 | `1_go_home` ~ `6_freedrive_plane` |
| 8 | [Practice 2: 특이점](../Practice/02_singularity/README.md) | 강사 시연. 스크립트로 보호 정지를 보여 주고 프리드라이브로 빠져나온다 | `2_singularity` |

8번은 강사 시연입니다. 시간이 모자라면 7번도 강사가 시연합니다.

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
  - [4. 이동 탭으로 로봇 움직이기 (조그)](../materials/teach_pendant/README.md#4-이동-탭으로-로봇-움직이기-조그) — 실습 1
  - [5. 손으로 직접 움직이기 (프리드라이브)](../materials/teach_pendant/README.md#5-손으로-직접-움직이기-프리드라이브) — 실습 2
- 슬라이드 11~12: 조인트와 포즈, TCP, 값이 6개인 이유
- 이어서: 모듈 8의 [실습 5: 그리퍼 동작 확인](../materials/teach_pendant/README.md#실습-5-그리퍼-동작-확인)을 여기서 먼저 합니다.

## 5. [기본명령어의 이해](05_basic_commands/README.md)

- 티치펜던트 README
  - [6. 첫 프로그램: 두 점 왕복하기](../materials/teach_pendant/README.md#6-첫-프로그램-두-점-왕복하기) — 실습 3
  - [7. MoveJ와 MoveL 비교하기](../materials/teach_pendant/README.md#7-movej와-movel-비교하기) — 실습 4
- 이어서 모두 함께: [로봇 스크립트 보내기](../materials/usb_programs/README.md)와 [Practice 2. 특이점](../Practice/02_singularity/README.md)
