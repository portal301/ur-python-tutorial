# 3일차: 카메라로 물체를 찾아 로봇이 집기 (시간이 남을 때)

[과정 전체](../README.md) · 이전: [2일차 목차](../Day2/README.md)

카메라가 물체를 어떻게 찾고, 로봇이 그 위치로 어떻게 가는지 설명하고 실행해서 보여 줍니다. 이 부분에서는 학생이 코드를 쓰지 않습니다. 수업은 [day3.pptx](day3.pptx)로 합니다.

직접 코드를 써 보고 싶은 학생에게는 [심화 실습](advanced/README.md)을 줍니다. 카메라 없이 집을 위치를 직접 재고 동작 순서를 직접 쓰는 도전 과제이고, 실습 1~8을 끝낸 뒤에 합니다. PPT에는 없습니다.

| 순서 | 내용 | 실행하는 파일 |
|---|---|---|
| 1 | 카메라에서 물체까지 거리 재기 | [code/1_distance.py](code/1_distance.py) |
| 2 | 색으로 물체 찾기 (OpenCV) | [code/2_color.py](code/2_color.py) |
| 3 | AI로 물체 찾기 (YOLO) | [code/3_yolo.py](code/3_yolo.py) |
| 4 | 사진 위의 점을 로봇이 갈 위치로 바꾸기 | 없음. PPT로 설명 |
| 5 | 로봇이 M 블록을 찾아 집기 | [4_pick_and_place](../extra/Session5_AI_robot/4_pick_and_place) 폴더의 1~4번 |

1~3은 로봇 없이 카메라와 PC만으로 합니다. 5의 준비, 실행 순서, 안전 주의는 [Practice 8](../Practice/08_ai_pick/README.md)에 있습니다. 카메라나 로봇이 준비되지 않으면 PPT 마지막 장의 영상으로 대신합니다.

## 1~3 준비

1. VS Code로 `Day3/code` 폴더를 엽니다.
2. 터미널에 설치 명령을 넣습니다. PC마다 한 번만 합니다.

   ```bash
   pip install pyrealsense2 opencv-python ultralytics
   ```

3. RealSense 카메라를 USB 3 단자에 연결합니다.
4. 파일을 열고 실행합니다. 끝낼 때는 카메라 화면을 한 번 누르고 `q`를 누릅니다.

`3_yolo.py`는 처음 실행할 때 모델 파일 `yolo11n.pt`(약 6 MB)를 인터넷에서 내려받습니다. 찾을 물체는 `TARGET`에 영어 이름으로 적습니다.

## 카메라가 없을 때

`Camera("")`의 따옴표 안에 파일 이름을 쓰면 카메라 대신 그 파일을 씁니다.

- `2_color.py`: `Camera("banana.png")`
- `3_yolo.py`: `Camera("dog.png")`로 바꾸고 `TARGET`은 `"dog"`
- RealSense 녹화 파일(`.bag`)도 쓸 수 있습니다. 사진에는 거리 값이 없어 거리가 0 cm로 나오므로, `1_distance.py`에는 카메라나 녹화 파일이 필요합니다.

## 확인한 것

- 1~3은 Python 3.12, pyrealsense2 2.56.4, opencv-python 4.12.0, ultralytics 8.3.180에서 녹화 파일과 사진으로 실행했습니다.
- 실제 카메라와 교육장 로봇으로는 아직 실행하지 않았습니다. 수업 전에 한 번 확인합니다.
