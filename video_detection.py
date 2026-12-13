from ultralytics import YOLO

# Load our trained model
model = YOLO(
    "runs/detect/runs/car_suv_final/weights/best.pt"
)

# Run detection on CCTV footage
results = model.predict(
    source="dataset/raw_videos/data/validation/S02/c006/vdo.avi",
    conf=0.25,
    save=True,
    show=False
)

print("Video detection completed!")