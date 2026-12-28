# 8. AI가 모양을 찾고 로봇이 집기

[Practice 목차](../README.md) · 이어지는 모듈: [8. 그리퍼 및 TCP 설정 실습](../../Day2/08_gripper_tcp/README.md) 다음 (2일차 끝) · 수준: 심화 · 진행: 강사 시연

## 보여 주는 것

그리퍼에 단 카메라가 판 위의 글자 블록을 찍고, 미리 학습한 YOLO 모델이 블록마다 이름, 위치, 회전 각도를 찾습니다. 로봇은 그 가운데 `M` 블록만 골라, 손목을 그 각도만큼 돌려 집고 정해진 곳에 놓습니다. 모델이 아는 이름은 `MR`, `MR_back`, `M`, `R`, `AI`, `LOGO` 여섯 가지입니다.

6일 과정 Session5의 마지막 단계 코드를 그대로 실행합니다. 이 시연에서는 코드를 고치지 않습니다.

- 코드 설명: [extra/Session5_AI_robot/4_pick_and_place/README.md](../../extra/Session5_AI_robot/4_pick_and_place/README.md)
- 시연 영상: 같은 README의 [4. 시연 영상](../../extra/Session5_AI_robot/4_pick_and_place/README.md#4-시연-영상)

## 현장에서 왜 중요한가

- 물건이 놓이는 위치와 방향이 매번 다르면 웨이포인트를 미리 가르칠 수 없습니다. 그래서 카메라로 위치를 찾고, 그 좌표를 로봇에 보내 집게 합니다.
- AI 모델은 학습한 모양만 알아봅니다. 로봇을 움직이는 코드보다 앞에 사진 모으기, 라벨 달기, 학습 단계가 있습니다. 6일 과정 Session5의 [1_collect_data](../../extra/Session5_AI_robot/1_collect_data), [2_data_preprocessing](../../extra/Session5_AI_robot/2_data_preprocessing), [3_yolo_vision_training](../../extra/Session5_AI_robot/3_yolo_vision_training) 폴더가 이 단계입니다.

## 학생이 해 볼 것

### 기본

1. 학생이 판 위에 `M` 블록과 다른 글자 블록 2~3개를 놓습니다.
2. 강사가 [4_pickup_obb.py](../../extra/Session5_AI_robot/4_pick_and_place/4_pickup_obb.py)를 실행합니다. 이름은 입력하지 않습니다. 집을 블록은 22행의 `TARGET = "M"`으로 정해 두었습니다.
3. 로봇이 `M` 블록만 집어 옮기는 것을 봅니다. `M` 블록이 없으면 안내 문구만 나오고 로봇은 움직이지 않습니다.

### 도전

- 블록의 방향을 돌려 놓고 다시 해 봅니다. 손목이 돌아가는 각도가 달라지는지 봅니다.
- 학습하지 않은 물체(지우개, 병뚜껑)를 판에 올려 봅니다. 모델이 그 물체를 무엇으로 알아보는지, 못 알아보는지 봅니다.
- 휴대폰 손전등으로 조명을 바꿔 봅니다. 찾는 결과가 달라지는지 봅니다.

두 도전 모두 결과는 실물로 확인해야 합니다.

## 필요한 장비와 소프트웨어

| 항목 | 이 코드가 쓰는 것 | 교육장 장비가 다르면 |
|---|---|---|
| 카메라 | Intel RealSense 깊이 카메라, 그리퍼에 부착. 파이썬에서 `pyrealsense2`로 읽음 | 카메라가 없으면 시연 영상으로 대신함 |
| 카메라 거치대 | [extra/CAD/realsense_mount.stl](../../extra/CAD/realsense_mount.stl) (3D 프린트) | 카메라 위치가 바뀌면 `tcp_camera` 값을 다시 재야 함. [move_to_obj_center.script](../../extra/Session5_AI_robot/4_pick_and_place/scripts/move_to_obj_center.script)와 [pickup_rg2ft.script](../../extra/Session5_AI_robot/4_pick_and_place/scripts/pickup_rg2ft.script)에 있음 |
| 그리퍼 | 기본값은 OnRobot RG2-FT(`pickup_rg2ft.script`) | 2FG7이면 아래 설정에서 `rg2ft` 대신 `2fg7`을 씀 |
| 블록 | 학습한 여섯 가지 글자 블록 | 다른 블록은 사진을 모아 다시 학습해야 함 |
| 노트북 | Python과 [extra/requirements.txt](../../extra/requirements.txt)의 패키지(opencv-python, pyrealsense2, ultralytics) | |
| 학습한 모델 | [weights/obb/weights_obb_v3_x.pt](../../extra/Session5_AI_robot/4_pick_and_place/weights/obb/weights_obb_v3_x.pt) (약 118 MB) | Git LFS로 받아야 함 |

### 처음 한 번만 할 설정

```bash
git lfs install
git lfs pull                                # 모델 파일 받기
cd extra
python ur_config.py 192.168.1.104 rg2ft     # 로봇 IP와 그리퍼. IP는 쓰는 로봇의 IP로 바꾸기
```

노트북 IP는 자동으로 찾으므로 파일마다 고치지 않습니다. 지금 설정은 `python ur_config.py`로 봅니다.

## 실행 순서 (강사)

```bash
cd extra/Session5_AI_robot/4_pick_and_place
python 1_gripper_example.py      # 그리퍼가 열리고 닫히는지 확인. 팔은 움직이지 않음
python 2_pose_init.py            # 로봇을 시작 자세로 보냄
python 3_move_to_obj_center.py   # M 블록의 중심 위로 이동
python 4_pickup_obb.py           # M 블록의 회전 각도를 맞춰 집고 옮김
```

`1_gripper_example.py`는 그리퍼가 닫혔다 열리면 정상입니다. 네 파일 모두 로봇이 다 움직여도 PC 프로그램이 계속 기다리므로 `Ctrl+C`로 끝낸 뒤 다음 파일을 실행합니다.

각 단계의 설명은 코드 README의 [2. 물체 Detect 후 중앙 이동](../../extra/Session5_AI_robot/4_pick_and_place/README.md#2-물체-detect-후-중앙-이동)과 [3. OBB 모델로 그리퍼와 물체 정렬 및 집기](../../extra/Session5_AI_robot/4_pick_and_place/README.md#3-obb-모델로-그리퍼와-물체-정렬-및-집기)에 있습니다. 학생이 빈칸을 채우며 해 볼 때는 [practice](../../extra/Session5_AI_robot/practice)와 [answer](../../extra/Session5_AI_robot/answer) 폴더를 씁니다.

## 안전 주의

- 로봇은 노트북이 보낸 좌표로 움직입니다. 처음 실행은 속도 슬라이더 30% 이하로 하고, 강사가 비상 정지 버튼 옆에 섭니다.
- 로봇이 움직이는 동안 판 위에 손을 넣지 않습니다.

## 수업 전에 교육장 로봇에서 확인할 것

- 교육장에 RealSense 카메라가 있는지. 없으면 가져갈지, 시연 영상으로 대신할지.
- 교육장 그리퍼가 RG2-FT인지, OnRobot URCap이 설치되어 있는지.
- 노트북과 로봇을 같은 네트워크에 연결할 수 있는지, 각각의 IP.
- 노트북이 30001번 포트로 보낸 스크립트에도 펜던트 속도 슬라이더가 적용되는지.
