import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작

from ultralytics import YOLO

if __name__ == "__main__":
	# Load a YOLO11n model
	model = YOLO("yolo11n.pt")
	# model = YOLO("yolo11n.yaml")

	# Train the model on the COCO8 example dataset for 100 epochs
	model.train(data="coco8.yaml", epochs=100, imgsz=640, device='cuda', name="coco8_test")
	#model.train(data="coco8.yaml", epochs=2, imgsz=640, device='cpu', name="coco8_test")
	# Run inference with the YOLO11n model on the 'dog.png' image
	results = model("image/dog.png", save=True, name="dog_result")
	results[0].show()
