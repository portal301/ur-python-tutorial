# 3일차: RealSense 카메라 실습 (시간이 남을 때)

[과정 전체](../README.md) · 이전: [2일차 목차](../Day2/README.md)

카메라로 거리를 재고 물체를 찾는 실습 3개입니다. 로봇은 움직이지 않습니다. 쉬운 것부터 순서대로 하고, 시간이 없으면 카메라 실습 1만 해도 됩니다. 수업은 [day3.pptx](day3.pptx)로 합니다.

| 카메라 실습 | 하는 일 | 난이도 | 빈칸 파일 | 전체 코드 |
|---|---|---|---|---|
| 1 | 클릭한 곳까지의 거리 재기 | 쉬움 | [practice/1_distance.py](practice/1_distance.py) | [full_code/1_distance.py](full_code/1_distance.py) |
| 2 | 노란색 물체 찾기 (OpenCV) | 보통 | [practice/2_color.py](practice/2_color.py) | [full_code/2_color.py](full_code/2_color.py) |
| 3 | AI로 물체 이름 찾기 (YOLO) | 어려움 | [practice/3_yolo.py](practice/3_yolo.py) | [full_code/3_yolo.py](full_code/3_yolo.py) |

## 준비

1. VS Code로 `Day3/practice` 폴더를 엽니다.
2. 터미널에 설치 명령을 넣습니다. PC마다 한 번만 합니다.

   ```bash
   pip install pyrealsense2 opencv-python ultralytics
   ```

3. RealSense 카메라를 USB 3 단자에 연결합니다.
4. 파일을 열어 주석 ①, ②, ③이 붙은 곳을 고치고 실행합니다. 끝낼 때는 카메라 화면을 한 번 누르고 `q`를 누릅니다.

카메라 실습 3은 처음 실행할 때 모델 파일 `yolo11n.pt`(약 6 MB)를 인터넷에서 내려받습니다.

## 카메라가 없을 때

`Camera("")`의 따옴표 안에 파일 이름을 쓰면 카메라 대신 그 파일을 씁니다.

- 카메라 실습 2: `Camera("banana.png")`
- 카메라 실습 3: `Camera("dog.png")`로 바꾸고 `TARGET`은 `"dog"`
- RealSense 녹화 파일(`.bag`)도 쓸 수 있습니다. 사진에는 거리 값이 없어 거리가 0 cm로 나오므로, 카메라 실습 1에는 카메라나 녹화 파일이 필요합니다.

## 확인한 것

- Python 3.12, pyrealsense2 2.56.4, opencv-python 4.12.0, ultralytics 8.3.180에서 녹화 파일과 사진으로 실행했습니다.
- 실제 카메라를 연결해서는 아직 실행하지 않았습니다. 수업 전에 한 번 확인합니다.
