import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작

from ultralytics import YOLO

if __name__ == "__main__":
	# Load a pretrained YOLO11n model
	model = YOLO("yolo11n-obb.yaml").load("weights/obb/best.pt")

	model.train(data="datasets/obb/data.yaml", epochs=100, imgsz=1024, device=0)

	results=model(source="eval_image.png",save=True)
	results[0].show()  # Display results

	path = model.export(format="onnx")  # Returns the path to the exported model
