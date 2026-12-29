# 협동로봇(UR) 기초 — 2일 과정

티치펜던트로 UR 협동로봇을 켜고, 움직이고, 프로그램을 만드는 2일 과정 자료입니다.
과정은 10개 모듈로 나뉩니다. 모듈마다 폴더가 있고, 폴더의 README에 그 모듈에서 쓰는 슬라이드 번호, 티치펜던트 README의 절, 고칠 것이 적혀 있습니다.

## 일정

| 일차 | 모듈 | 준비된 자료 |
|---|---|---|
| [1일차](Day1/README.md) | [1. 협동로봇의 이해](Day1/01_cobot_intro/README.md) | 있음 |
| | [2. 로봇 하드웨어의 이해](Day1/02_robot_hardware/README.md) | 있음 |
| | [3. 전용 소프트웨어 사용법의 이해](Day1/03_polyscope_software/README.md) | 있음 |
| | [4. 직접교시 및 조그 기능 실습](Day1/04_jog_freedrive/README.md) | 있음 |
| | [5. 기본명령어의 이해](Day1/05_basic_commands/README.md) | 일부 |
| [2일차](Day2/README.md) | [6. 그리퍼 및 TCP 설정 실습](Day2/06_gripper_tcp/README.md) | 일부 |
| | [7. 기본명령어 활용 실습](Day2/07_basic_commands_practice/README.md) | 있음 |
| | [8. 고급명령어의 이해 및 활용 실습](Day2/08_advanced_commands/README.md) | 일부 (day2_v2.pptx) |
| | [9. 안전 및 유지보수](Day2/09_safety_maintenance/README.md) | 일부 |
| | [10. I/O 설정](Day2/10_io_setup/README.md) | 수업에서 뺌 |
| [3일차](Day3/README.md) | 시간이 남을 때: 카메라로 물체를 찾아 로봇이 집는 원리와 실행 | 있음 |
| | [심화 실습](Day3/advanced/README.md): 집을 위치와 동작 순서를 직접 정해 물체 집어 오기 | 있음 |

실습은 로봇을 직접 움직여 익숙해지는 것부터 하고, 프로그램 만들기는 뒤에 합니다. 그래서 실습 순서가 모듈 순서와 조금 다릅니다. 실습 순서는 [1일차](Day1/README.md#실습-순서)와 [2일차](Day2/README.md#실습-순서) 목차에 있습니다.

모듈 실습을 빨리 끝낸 학생에게 줄 도전 과제 8개는 [Practice](Practice/README.md)에 있습니다. 설정 값을 틀리게 넣거나 바꾸면 로봇이 어떻게 움직이는지 직접 보는 실습입니다.

## 폴더 구조

```
Day1/, Day2/        모듈별 폴더. README에 쓸 자료, 고칠 것, 빠진 것을 적음
Day3/               카메라로 물체를 찾아 로봇이 집는 원리. PPT, 보여 줄 때 실행하는 코드(code/), 심화 실습(advanced/)
Practice/           모듈 실습 다음에 쓰는 도전 과제 실습 8개 (강사용 README)
practice_programs/  학생에게 주는 폴더. 로봇 스크립트 실습 1~8의 빈칸 파일(practice/), 로봇으로 보내는 send.py
answer/             강사용 전체 코드. 실습 1~8과 3일차 심화 실습
materials/
  robot_intro/      슬라이드 robot_intro.pptx (16장)
  teach_pendant/    티치펜던트 실습 README (0~12절)
  gripper_urcaps/   URCaps 설명 (6일 과정 Session2 lecture1에서 두 절만 옮긴 사본)
  scripts/          io_control.script (6일 과정 Session1 lecture2에서 복사)
extra/              6일 과정 자료. 이 과정에서는 쓰지 않고, 모듈 README가 강사 참고용으로만 링크함
```

## 학생에게 실습 파일 나눠 주기

`practice_programs` 폴더 하나만 압축해서 줍니다. 전체 코드는 `answer` 폴더에 있어서 들어가지 않습니다. 이 저장소는 공개되어 있고 `answer`도 보이므로, 저장소 주소 대신 압축 파일을 줍니다.

1. `practice_programs/send.py`의 `ROBOT_IP`를 확인합니다. 로봇이 여러 대이면 `"127.0.0.1"`로 되돌려서 주고, 조마다 자기 로봇의 주소를 쓰게 합니다. 한 로봇의 주소를 그대로 주면 다른 조가 그 로봇을 움직일 수 있습니다.
2. `practice_programs` 폴더를 압축해 공유 드라이브 링크나 USB로 줍니다.
3. 학생은 압축을 풀고, VS Code의 `File` → `Open Folder...`로 `send.py`가 바로 보이는 `practice_programs` 폴더를 엽니다.

## 실습 환경

- 로봇: Universal Robots UR3e (교육장 장비)
- 그리퍼, PolyScope 버전: 교육장에 확인 중
- `materials/`의 자료는 대부분 UR3e·OnRobot 2FG7 기준으로 쓰여 있습니다. 고칠 곳은 각 모듈 README의 「고칠 것」에 적었습니다.

## 자료 출처

- `materials/robot_intro`, `materials/teach_pendant`: main 브랜치의 `Session0_robot_basics`를 그대로 가져왔습니다. 슬라이드 사진의 출처는 슬라이드 16장과 `image_credits.json`에 있습니다. PolyScope 화면은 Universal Robots 「UR3e 사용자 설명서」(PolyScope 5)에서 가져왔습니다. © Universal Robots A/S
- `extra/`: 6day-course 브랜치의 6일 과정 자료를 폴더 배치 그대로 옮겨 둔 것입니다. 파일 내용은 바꾸지 않았습니다.
- 슬라이드(.pptx)는 GitHub에서 미리 보기가 되지 않습니다. 내려받아 PowerPoint로 엽니다.
