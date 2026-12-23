# 8. AI가 모양을 찾고 로봇이 집기

[Practice 목차](../README.md) · 이어지는 모듈: [8. 그리퍼 및 TCP 설정 실습](../../Day2/08_gripper_tcp/README.md) 다음 (2일차 끝) · 수준: 심화 · 진행: 강사 시연

## 보여 주는 것

학생이 노트북에 모양 이름을 입력하면, 그리퍼에 단 카메라가 판 위의 블록을 찍습니다. 미리 학습한 YOLO 모델이 그 모양의 위치와 회전 각도를 찾고, 로봇은 손목을 그 각도만큼 돌려 블록을 집어 정해진 곳에 놓습니다. 모델이 아는 모양은 circle, ring, square, rectangle, hexagon, oval 여섯 가지입니다.

6일 과정 Session5의 마지막 단계 코드를 그대로 실행합니다. 이 시연에서는 코드를 고치지 않습니다.

- 코드 설명: [extra/Session5_AI_robot/4_pick_and_place/README.md](../../extra/Session5_AI_robot/4_pick_and_place/README.md)
- 시연 영상: 같은 README의 [4. 시연 영상](../../extra/Session5_AI_robot/4_pick_and_place/README.md#4-시연-영상)

## 현장에서 왜 중요한가

- 물건이 놓이는 위치와 방향이 매번 다르면 웨이포인트를 미리 가르칠 수 없습니다. 그래서 카메라로 위치를 찾고, 그 좌표를 로봇에 보내 집게 합니다.
- AI 모델은 학습한 모양만 알아봅니다. 로봇을 움직이는 코드보다 앞에 사진 모으기, 라벨 달기, 학습 단계가 있습니다. 6일 과정 Session5의 [1_collect_data](../../extra/Session5_AI_robot/1_collect_data), [2_data_preprocessing](../../extra/Session5_AI_robot/2_data_preprocessing), [3_yolo_vision_training](../../extra/Session5_AI_robot/3_yolo_vision_training) 폴더가 이 단계입니다.

## 학생이 해 볼 것

### 기본

1. 강사가 판 위에 모양 블록 3~4개를 놓습니다.
2. 학생이 노트북 화면의 「찾고자 하는 객체 이름을 입력하세요:」에 모양 이름을 입력합니다([4_pickup_obb.py 143행](../../extra/Session5_AI_robot/4_pick_and_place/4_pickup_obb.py#L143)).
3. 로봇이 그 블록을 집어 옮기는 것을 봅니다.

### 도전

- 블록의 방향을 돌려 놓고 다시 해 봅니다. 손목이 돌아가는 각도가 달라지는지 봅니다.
- 학습하지 않은 물체(지우개, 병뚜껑)를 판에 올려 봅니다. 모델이 그 물체를 무엇으로 알아보는지, 못 알아보는지 봅니다.
- 휴대폰 손전등으로 조명을 바꿔 봅니다. 찾는 결과가 달라지는지 봅니다.

두 도전 모두 결과는 실물로 확인해야 합니다.

## 필요한 장비와 소프트웨어

| 항목 | 이 코드가 쓰는 것 | 교육장 장비가 다르면 |
|---|---|---|
| 카메라 | Intel RealSense 깊이 카메라, 그리퍼에 부착. 파이썬에서 `pyrealsense2`로 읽음 | 카메라가 없으면 시연 영상으로 대신함 |
| 카메라 거치대 | [extra/CAD/realsense_mount.stl](../../extra/CAD/realsense_mount.stl) (3D 프린트) | 카메라 위치가 바뀌면 카메라 TCP 값 `tcp_camera`([move_to_obj_center.script 6행](../../extra/Session5_AI_robot/4_pick_and_place/scripts/move_to_obj_center.script#L6), [pickup.script 1326행](../../extra/Session5_AI_robot/4_pick_and_place/scripts/pickup.script#L1326))를 다시 재야 함 |
| 그리퍼 | `pickup.script`는 OnRobot 2FG7 함수(`twofg_grip`, `twofg_release`)를 씀 | 교육장 그리퍼의 URCap 함수로 바꿔야 함 |
| 블록 | 학습한 여섯 가지 모양. [extra/CAD](../../extra/CAD)의 `onrobot_*.stl` 6개 (3D 프린트) | |
| 노트북 | Python과 [extra/requirements.txt](../../extra/requirements.txt)의 패키지(opencv-python, pyrealsense2, ultralytics) | |
| 학습한 모델 | `weights/obb/best.pt`([4_pickup_obb.py 17행](../../extra/Session5_AI_robot/4_pick_and_place/4_pickup_obb.py#L17)) | |
| 네트워크 | 아래 「IP를 넣을 곳」 | 노트북과 로봇이 같은 네트워크에 있어야 함 |

### IP를 넣을 곳

세 단계 파일과 로봇에 보내는 스크립트 세 개에 IP가 따로 적혀 있습니다. 모두 같은 값으로 바꿉니다.

| 값 | 파일과 줄 |
|---|---|
| 노트북 IP (`server_ip`) | [2_pose_init.py 13행](../../extra/Session5_AI_robot/4_pick_and_place/2_pose_init.py#L13), [3_move_to_obj_center.py 27행](../../extra/Session5_AI_robot/4_pick_and_place/3_move_to_obj_center.py#L27), [4_pickup_obb.py 14행](../../extra/Session5_AI_robot/4_pick_and_place/4_pickup_obb.py#L14), [pose_init.script 2행](../../extra/Session5_AI_robot/4_pick_and_place/scripts/pose_init.script#L2), [move_to_obj_center.script 2행](../../extra/Session5_AI_robot/4_pick_and_place/scripts/move_to_obj_center.script#L2), [pickup.script 1322행](../../extra/Session5_AI_robot/4_pick_and_place/scripts/pickup.script#L1322) |
| 로봇 IP (`robot_ip`) | [2_pose_init.py 14행](../../extra/Session5_AI_robot/4_pick_and_place/2_pose_init.py#L14), [3_move_to_obj_center.py 28행](../../extra/Session5_AI_robot/4_pick_and_place/3_move_to_obj_center.py#L28), [4_pickup_obb.py 15행](../../extra/Session5_AI_robot/4_pick_and_place/4_pickup_obb.py#L15) |

## 실행 순서 (강사)

스크립트가 `scripts/`, `weights/`를 상대 경로로 읽으므로 그 폴더에서 실행합니다.

```bash
cd extra/Session5_AI_robot/4_pick_and_place
python 2_pose_init.py            # 로봇을 시작 자세로 보냄
python 3_move_to_obj_center.py   # Detection 모델로 고른 물체의 중심 위로 이동
python 4_pickup_obb.py           # OBB 모델로 회전 각도를 구해 집고 옮김
```

각 단계의 설명은 코드 README의 [2. 물체 Detect 후 중앙 이동](../../extra/Session5_AI_robot/4_pick_and_place/README.md#2-물체-detect-후-중앙-이동)과 [3. OBB 모델로 그리퍼와 물체 정렬 및 집기](../../extra/Session5_AI_robot/4_pick_and_place/README.md#3-obb-모델로-그리퍼와-물체-정렬-및-집기)에 있습니다.

## 안전 주의

- 로봇은 노트북이 보낸 좌표로 움직입니다. 처음 실행은 속도 슬라이더 30% 이하로 하고, 강사가 비상 정지 버튼 옆에 섭니다.
- 로봇이 움직이는 동안 판 위에 손을 넣지 않습니다.

## 수업 전에 교육장 로봇에서 확인할 것

- 교육장에 RealSense 카메라가 있는지. 없으면 가져갈지, 시연 영상으로 대신할지.
- 교육장 그리퍼의 기종과 URCap 함수.
- 노트북과 로봇을 같은 네트워크에 연결할 수 있는지, 각각의 IP.
- 노트북이 30001번 포트로 보낸 스크립트에도 펜던트 속도 슬라이더가 적용되는지.
