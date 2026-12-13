import cv2
from pathlib import Path

video_folder = Path("dataset/raw_videos/data")

videos = list(video_folder.rglob("*.avi"))

print(f"Total videos found: {len(videos)}")

for video in videos:
    cap = cv2.VideoCapture(str(video))

    if not cap.isOpened():
        print(f"\nCould not open: {video}")
        continue

    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    duration = frames / fps if fps > 0 else 0

    print("\nVideo:", video)
    print("Resolution:", width, "x", height)
    print("FPS:", fps)
    print("Frames:", frames)
    print("Duration:", round(duration, 2), "seconds")

    cap.release()