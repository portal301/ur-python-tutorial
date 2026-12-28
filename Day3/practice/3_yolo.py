# 카메라 실습 3: AI(YOLO)로 물체를 찾아 이름과 거리 표시하기
# 끝낼 때는 카메라 화면을 누르고 q
import cv2
from ultralytics import YOLO
from camera import Camera

cam = Camera("")   # 비워 두면 카메라. 사진은 "dog.png"
# 물체 80종을 미리 학습한 모델. 처음 한 번 내려받음
model = YOLO("yolo11n.pt")
# ① 찾을 물체의 영어 이름. 예: cup, bottle, cell phone
TARGET = ""

while cv2.waitKey(30) != ord("q"):
    image = cam.read()
    result = model(image, verbose=False)[0]
    for box in result.boxes:
        name = model.names[int(box.cls[0])]
        score = float(box.conf[0])   # 점수 0 ~ 1
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        color = (160, 160, 160)
        # ② 점수가 0.5보다 클 때만. 0을 0.5로 바꾸기
        if name == TARGET and score > 0:
            color = (0, 0, 255)
            # ③ 상자의 가운데 점으로 바꾸기
            #    x는 (x1 + x2) // 2
            cx, cy = x1, y1
            cm = cam.distance(cx, cy) * 100
            print(f"{name} ({cx}, {cy})  거리 {cm:.0f} cm")
        cv2.rectangle(image, (x1, y1), (x2, y2), color, 2)
        cv2.putText(image, f"{name} {score:.2f}",
                    (x1, y1 - 6), 0, 0.6, color, 2)
    cv2.imshow("camera", image)
