import cv2
from pathlib import Path

video_path = Path(
    "dataset/raw_videos/data/train/S01/c001/vdo.avi"
)

output_folder = Path("dataset/preview")
output_folder.mkdir(parents=True, exist_ok=True)

cap = cv2.VideoCapture(str(video_path))

fps = cap.get(cv2.CAP_PROP_FPS)
duration = cap.get(cv2.CAP_PROP_FRAME_COUNT) / fps

for second in range(0, int(duration), 20):

    cap.set(cv2.CAP_PROP_POS_MSEC, second * 1000)

    success, frame = cap.read()

    if success:
        filename = output_folder / f"frame_{second}.jpg"
        cv2.imwrite(str(filename), frame)
        print("Saved:", filename)

cap.release()

print("Preview extraction complete!")