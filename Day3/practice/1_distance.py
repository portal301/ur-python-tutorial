# 카메라 실습 1: 화면을 클릭한 곳까지의 거리 재기
# 끝낼 때는 카메라 화면을 누르고 q
import cv2
from camera import Camera

cam = Camera("")     # 비워 두면 RealSense 카메라
point = [320, 180]   # 거리를 잴 곳. 클릭하면 바뀜


def click(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        point[:] = [x, y]


cv2.namedWindow("camera")
cv2.setMouseCallback("camera", click)

while cv2.waitKey(30) != ord("q"):
    image = cam.read()
    x, y = point
    # ① (x, y)까지의 거리 읽기. 단위는 m
    #    cam.distance(x, y) 사용
    distance = 0
    # ② m를 cm로 바꾸기. 1 m = 100 cm
    cm = distance
    cv2.circle(image, (x, y), 6, (0, 0, 255), -1)
    cv2.putText(image, f"{cm:.0f} cm", (x + 12, y),
                0, 1, (0, 0, 255), 2)
    cv2.imshow("camera", image)
