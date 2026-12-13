from ultralytics import YOLO

# Load pretrained YOLO11 Nano
model = YOLO("yolo11n.pt")

# Train the model
model.train(
    data="dataset/data.yaml",
    epochs=30,
    imgsz=416,
    batch=2,
    device="cpu",
    workers=0,
    patience=10,
    project="runs",
    name="car_suv_final"
)