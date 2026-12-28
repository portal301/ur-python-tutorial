# 카메라 실습 2: 노란색 물체를 찾아 가운데 점 표시하기
# 끝낼 때는 카메라 화면을 누르고 q
import cv2
from camera import Camera

cam = Camera("")   # 비워 두면 카메라. 사진은 "banana.png"

# ① 찾을 색의 범위 (색, 진한 정도, 밝기)
#    노란색: (20, 100, 100)부터 (35, 255, 255)까지
LOW = (0, 0, 0)
HIGH = (0, 0, 0)

while cv2.waitKey(30) != ord("q"):
    image = cam.read()
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    # 범위 안의 색만 흰색으로 바꾸기
    mask = cv2.inRange(hsv, LOW, HIGH)
    shapes, _ = cv2.findContours(
        mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    big = max(shapes, key=cv2.contourArea, default=None)
    # ② 작은 점은 무시하기. 0을 500으로 바꾸기
    if big is not None and cv2.contourArea(big) > 0:
        x, y, w, h = cv2.boundingRect(big)
        # ③ 상자의 가운데 점으로 바꾸기
        #    x에는 w의 절반, y에는 h의 절반을 더하기
        cx, cy = x, y
        cm = cam.distance(cx, cy) * 100
        print(f"가운데 ({cx}, {cy})  거리 {cm:.0f} cm")
        cv2.rectangle(image, (x, y), (x + w, y + h),
                      (0, 0, 255), 2)
        cv2.circle(image, (cx, cy), 6, (0, 0, 255), -1)
    cv2.imshow("camera", image)
    cv2.imshow("mask", mask)
