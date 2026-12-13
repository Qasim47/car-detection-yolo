from ultralytics import YOLO

# Load our trained model
model = YOLO(
    "runs/detect/runs/car_suv_final/weights/best.pt"
)

# Run detection on an image
results = model.predict(
    source="dataset/images/val",
    conf=0.25,
    save=True
)

print("Detection completed!")