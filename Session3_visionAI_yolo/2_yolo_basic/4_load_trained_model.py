import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작

from ultralytics import YOLO
import cv2

if __name__ == "__main__":
    # Load trained weights
    model = YOLO("runs/detect/coco8_pretrained_test/weights/best.pt")

    # Open webcam (1번 카메라, 영상이 안 나오면 0, 1, 2로 바꿔보세요)
    cap = cv2.VideoCapture(1)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # YOLO 모델로 객체 탐지
        results = model(frame)

        # 결과 이미지 얻기
        annotated_frame = results[0].plot()

        # 화면에 표시
        cv2.imshow("YOLO Real-time Detection", annotated_frame)

        # 'q' 키를 누르면 종료
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()