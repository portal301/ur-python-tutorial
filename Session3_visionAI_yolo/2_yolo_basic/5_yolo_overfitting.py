import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))   # 어디서 실행해도 이 파일이 있는 폴더를 기준으로 동작

from ultralytics import YOLO, settings

if __name__ == "__main__":
	# 비어있는 모델에 사진 4장만 300번 반복해서 보여줍니다. (통째로 외우게 만들기)
	# mosaic=0 : 사진을 섞어서 변형하는 기능을 꺼서, 더 쉽게 외우게 합니다.
	model = YOLO("yolo11n.yaml")
	model.train(data="coco8.yaml", epochs=300, imgsz=640, device='cuda', name="overfit_test",
				mosaic=0, optimizer="AdamW", lr0=0.001, patience=0)

	# 마지막 epoch의 가중치를 불러옵니다.
	model = YOLO(model.trainer.last)

	# 외운 사진(train)과 처음 보는 사진(val)의 점수를 비교합니다.
	train_score = model.val(data="coco8.yaml", split="train", name="overfit_score_train").box.map50
	val_score = model.val(data="coco8.yaml", split="val", name="overfit_score_val").box.map50
	print(f"외운 사진 점수(mAP50): {train_score:.2f}")
	print(f"처음 보는 사진 점수(mAP50): {val_score:.2f}")

	# 외운 사진 1장과 처음 보는 사진 1장을 눈으로 비교합니다.
	seen = settings["datasets_dir"] + "/coco8/images/train/000000000009.jpg"
	model(seen, save=True, name="overfit_seen")[0].show()
	model("image/dog.png", save=True, name="overfit_unseen")[0].show()
