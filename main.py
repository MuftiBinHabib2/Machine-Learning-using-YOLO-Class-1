# from ultralytics import YOLO
# model = YOLO('yolo11n.pt')
# model.predict(source=0, save=True)

from ultralytics import YOLO

model = YOLO("yolov8n.pt")  # fastest model

model.predict(source=0, device="cpu", show=True)