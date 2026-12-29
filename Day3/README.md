# 3일차: 카메라로 물체를 찾아 로봇이 집기 (시간이 남을 때)

[과정 전체](../README.md) · 이전: [2일차 목차](../Day2/README.md)

카메라가 물체를 어떻게 찾고, 로봇이 그 위치로 어떻게 가는지 설명하고 실행해서 보여 줍니다. 이 부분에서는 학생이 코드를 쓰지 않습니다. 수업은 [day3.pptx](day3.pptx)로 합니다.

카메라 내용에 들어가기 전에 준비로 [실습 9](../practice_programs/README.md)(두 점 사이를 왕복)를 합니다. 1, 2일차처럼 빈칸을 채워 `send.py`로 보내는 실습이고, 3일차에서 학생이 코드를 쓰는 것은 이 실습뿐입니다. `send.py`를 실행할 때 아래 1~3에 쓰는 패키지도 자동으로 설치됩니다. 화면은 day3.pptx의 「3일차: 로봇으로 보내기 복습」 세 장입니다.

직접 코드를 써 보고 싶은 학생에게는 [심화 실습](advanced/README.md)을 줍니다. 카메라 없이 집을 위치를 직접 재고 동작 순서를 직접 쓰는 도전 과제이고, 실습 1~8을 끝낸 뒤에 합니다. PPT에는 없습니다.

| 순서 | 내용 | 실행하는 파일 |
|---|---|---|
| 준비 | 로봇으로 보내기 복습: 두 점 사이를 왕복 (실습 9) | [practice_programs](../practice_programs/README.md)의 `send.py`에서 `9` |
| 1 | 카메라에서 물체까지 거리 재기 | [code/1_distance.py](code/1_distance.py) |
| 2 | 색으로 물체 찾기 (OpenCV) | [code/2_color.py](code/2_color.py) |
| 3 | AI로 물체 찾기 (YOLO) | [code/3_yolo.py](code/3_yolo.py) |
| 4 | 사진 위의 점을 로봇이 갈 위치로 바꾸기 | 없음. PPT로 설명 |
| 5 | 로봇이 M 블록을 찾아 집기 | [4_pick_and_place](../extra/Session5_AI_robot/4_pick_and_place) 폴더의 1~4번 |

1~3은 로봇 없이 카메라와 PC만으로 합니다. 5의 준비, 실행 순서, 안전 주의는 [Practice 8](../Practice/08_ai_pick/README.md)에 있습니다. 카메라나 로봇이 준비되지 않으면 PPT 마지막 장의 영상으로 대신합니다.

## 1~3 준비

1. 파이썬 버전을 확인합니다. 3.11 ~ 3.14여야 아래 세 패키지가 모두 설치됩니다.

   ```bash
   python --version
   ```

2. VS Code로 `Day3/code` 폴더를 엽니다.
3. 터미널에 설치 명령을 넣습니다. PC마다 한 번만 하고, 인터넷이 필요합니다. 인터넷이 되는 상태에서 [practice_programs/send.py](../practice_programs/send.py)를 한 번 실행했다면 그때 설치되므로 이 단계는 건너뜁니다.

   ```bash
   pip install pyrealsense2 opencv-python ultralytics
   ```

4. RealSense 카메라를 노트북의 USB 3 단자에 허브 없이 연결합니다.
5. [code/0_check.py](code/0_check.py)를 실행합니다. 파이썬 버전, 패키지 세 개, 카메라를 확인해 `[됨]` 또는 `[안 됨]`으로 알려 줍니다.
6. 1~3의 파일을 열고 실행합니다. 끝낼 때는 카메라 화면을 한 번 누르고 `q`를 누릅니다.

2026-12-29 기준 python.org에서 새로 받으면 3.15가 설치되는데, pyrealsense2는 3.14용까지만 있습니다. 3.15인 PC는 `py install 3.13`으로 3.13을 더 설치하고, `py -V:3.13 -m pip install pyrealsense2 opencv-python ultralytics`로 설치한 뒤, VS Code 오른쪽 아래의 파이썬 버전을 눌러 3.13을 고릅니다. 이 방법은 파이썬 공식 문서에 있는 명령이고, 교육장 PC에서 해 본 것은 아닙니다.

설치가 `OSError`와 `Windows Long Path` 안내로 멈추면, 같은 `pip install` 명령을 한 번 더 실행합니다. Microsoft Store에서 설치한 파이썬은 패키지 폴더의 경로가 길어서, torch의 파일 하나가 Windows의 경로 길이 제한(260자)을 넘기 때문입니다. 2026-12-29에 강사 노트북에서 이 오류가 났고, 한 번 더 실행하니 나머지가 설치되었습니다. 빠진 것은 torch의 라이선스 글 파일뿐이라 실행에는 문제가 없었습니다.

한 번 더 실행해도 같은 오류면 짧은 폴더에 따로 설치하고, 실행도 그 파이썬으로 합니다. 계산으로는 Windows 사용자 이름이 7자 이상일 때 이렇게 됩니다(해 보지 않았습니다). 짧은 폴더에 설치하는 방법은 같은 노트북의 다른 폴더에서 확인했고, `C:\cam`으로는 해 보지 않았습니다. 아래 명령은 VS Code 터미널이 `Day3/code` 폴더에 있을 때의 것입니다.

```bash
python -m venv C:\cam
C:\cam\Scripts\python -m pip install pyrealsense2 opencv-python ultralytics
C:\cam\Scripts\python 0_check.py
```

`3_yolo.py`는 처음 실행할 때 모델 파일 `yolo11n.pt`(약 6 MB)를 인터넷에서 내려받습니다. 찾을 물체는 `TARGET`에 영어 이름으로 적습니다.

## 카메라가 없을 때

`Camera("")`의 따옴표 안에 파일 이름을 쓰면 카메라 대신 그 파일을 씁니다.

- `2_color.py`: `Camera("banana.png")`
- `3_yolo.py`: `Camera("dog.png")`로 바꾸고 `TARGET`은 `"dog"`
- RealSense 녹화 파일(`.bag`)도 쓸 수 있습니다. 사진에는 거리 값이 없어 거리가 0 cm로 나오므로, `1_distance.py`에는 카메라나 녹화 파일이 필요합니다.

## 학생이 직접 실행할 때

조마다 PC, 카메라, 로봇이 있으면 학생이 직접 실행하고 값을 바꿔 봅니다. 코드를 새로 쓰지는 않습니다.

| 순서 | 실행하는 파일 | 학생이 바꿔 볼 것 |
|---|---|---|
| 준비 | `0_check.py` | 없음. 모두 `[됨]`이 될 때까지 |
| 1 | `1_distance.py` | 물체를 가까이, 멀리 놓고 클릭. 자로 잰 거리와 비교 |
| 2 | `2_color.py` | 9~10행 `LOW`, `HIGH`의 첫 숫자(색). 다른 색 물체 찾기 |
| 3 | `3_yolo.py` | 11행 `TARGET`의 이름(`"cup"`, `"bottle"`, `"cell phone"`), 22행의 점수 기준 0.5 |
| 5 | `4_pick_and_place`의 1~4번 | 블록의 위치와 방향 |

학생 PC에 복사할 것:

- 1~3: `Day3/code` 폴더. 모델 파일 `yolo11n.pt`를 같은 폴더에 넣어 두면 `3_yolo.py`가 모델을 내려받지 않습니다.
- 5: `extra/ur_config.py`와 `extra/Session5_AI_robot/4_pick_and_place` 폴더를 폴더 구조 그대로 복사합니다. 모델 파일까지 약 140 MB입니다.

5에서는 로봇이 노트북의 12345번 포트로 접속해 집을 위치를 받아 갑니다. 처음 실행할 때 Windows 보안 창이 뜨면 허용합니다. 로봇이 위치를 받지 못하면 펜던트에 「No position data from PC. Program stopped.」 창이 뜨고 프로그램이 멈춥니다.

5의 모델 파일은 블록 종류에 맞아야 합니다. `4_pickup_obb.py`의 21행과 22행에서 정합니다.

| 블록 | 21행 `weight_path` | 22행 `TARGET`에 쓸 수 있는 이름 |
|---|---|---|
| 글자 블록 (기본값) | `weights/obb/weights_obb_v3_x.pt` | `MR`, `MR_back`, `M`, `R`, `AI`, `LOGO` |
| 모양 블록 (검은색) | `weights/obb/best.pt` | `circle`, `hexagon`, `oval`, `rectangle`, `ring`, `square` |

`3_move_to_obj_center.py`가 쓰는 모델(`weights/detection/best.pt`)은 글자 블록만 압니다. 모양 블록으로 할 때는 3번을 건너뛰고 1, 2, 4번만 실행합니다.

## 확인한 것

- 1~3은 Python 3.12, pyrealsense2 2.56.4, opencv-python 4.12.0, ultralytics 8.3.180에서 녹화 파일과 사진으로 실행했습니다.
- 2026-12-29에 Python 3.11.9에서 위 설치 명령을 새로 실행했습니다(7분). pyrealsense2 2.59.2, opencv-python 5.1.0, ultralytics 8.4.265, torch 2.16.0(CPU)이 설치되었습니다. 이 버전으로 `2_color.py`와 `3_yolo.py`를 사진으로(화면 창은 띄우지 않고), `0_check.py`를 카메라 없이 실행했습니다.
- 같은 버전에서 5의 모델 세 개가 열리는 것을 확인했습니다. 모양 블록 모델(`weights/obb/best.pt`)은 저장소에 있는 모양 블록 사진에서 블록을 찾았습니다. 글자 블록 모델은 저장소에 글자 블록 사진이 없어, 블록을 찾는 것까지는 확인하지 못했습니다. 글자 블록 모델은 CPU로 사진 한 장에 0.6~2초가 걸렸습니다.
- 2026-12-29에 강사 노트북의 파이썬(Microsoft Store에서 설치한 3.11.9)에도 같은 명령으로 설치했습니다. 처음에는 위의 Long Path 오류로 멈췄고, 한 번 더 실행해 설치를 마쳤습니다. `0_check.py`는 카메라 줄만 `[안 됨]`이었고, `yolo11n.pt`는 `dog.png`에서 dog 0.91을 찾았습니다.
- 실제 카메라와 교육장 로봇으로는 아직 실행하지 않았습니다. 수업 전에 한 번 확인합니다.
