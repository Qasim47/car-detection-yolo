from pathlib import Path

images = Path("dataset/images/train")
labels = Path("dataset/labels/train")

created = 0

for image in images.glob("*.jpg"):
    label = labels / (image.stem + ".txt")

    if not label.exists():
        label.touch()
        created += 1

print("Empty label files created:", created)