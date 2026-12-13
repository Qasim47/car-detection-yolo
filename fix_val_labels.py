from pathlib import Path

images = Path("dataset/images/val")
labels = Path("dataset/labels/val")

created = 0

for image in images.glob("*.jpg"):
    label = labels / (image.stem + ".txt")

    if not label.exists():
        label.touch()
        created += 1

print("Empty validation labels created:", created)