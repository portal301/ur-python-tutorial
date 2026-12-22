import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작

from ultralytics import YOLO

if __name__ == '__main__':
    # Load a model
	model = YOLO("yolo11n.yaml").load("runs/detect/train/weights/best.pt")  # build from YAML and transfer weights
	# Train the model
	results = model("image/ex1.png")
	results[0].show()