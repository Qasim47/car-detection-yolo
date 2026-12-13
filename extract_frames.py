import cv2
from pathlib import Path

videos = {
    "train": [
        "data/train/S01/c001/vdo.avi",
        "data/train/S03/c010/vdo.avi",
        "data/train/S04/c016/vdo.avi"
    ],
    "val": [
        "data/validation/S02/c006/vdo.avi"
    ]
}

base = Path("dataset/raw_videos")

for split, video_list in videos.items():

    output = Path("dataset/images") / split
    output.mkdir(parents=True, exist_ok=True)

    for video in video_list:

        video_path = base / video
        cap = cv2.VideoCapture(str(video_path))

        if not cap.isOpened():
            print("Could not open:", video_path)
            continue

        fps = cap.get(cv2.CAP_PROP_FPS)
        interval = int(fps * 5)

        frame_number = 0
        saved = 0

        while True:
            success, frame = cap.read()

            if not success:
                break

            if frame_number % interval == 0:
                filename = (
                    output / f"{Path(video).parts[-2]}_{saved:04d}.jpg"
                )

                cv2.imwrite(str(filename), frame)
                saved += 1

            frame_number += 1

        cap.release()

        print(f"{video}: {saved} images extracted")

print("Extraction complete!")