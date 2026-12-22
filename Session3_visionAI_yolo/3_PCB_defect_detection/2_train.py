import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작

from ultralytics import YOLO

if __name__ == '__main__':
    # Load a model
	model = YOLO("yolo11n.yaml").load("yolo11n.pt")  # build from YAML and transfer weights
	# Train the model
	model.train(data="datasets/data.yaml", epochs=100, imgsz=640, device='cuda')
	#model.train(data="datasets/data.yaml", epochs=3, imgsz=640, device='cpu')
	# Test the model
	results = model("datasets/images/test/04_spur_19.jpg")
	results[0].show()