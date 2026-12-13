from pathlib import Path
from collections import Counter

images = Path("dataset/images/val")
labels = Path("dataset/labels/val")

image_files = list(images.glob("*.jpg"))

class_counts = Counter()
missing = []
invalid = []

for image in image_files:
    label = labels / (image.stem + ".txt")

    if not label.exists():
        missing.append(image.name)
        continue

    for line in label.read_text().strip().splitlines():
        if not line:
            continue

        values = line.split()

        if len(values) != 5 or values[0] not in ("0", "1"):
            invalid.append((image.name, line))
            continue

        class_counts[values[0]] += 1

print("Validation images:", len(image_files))
print("Label files:", len(list(labels.glob("*.txt"))))
print("Car annotations:", class_counts["0"])
print("SUV annotations:", class_counts["1"])
print("Missing labels:", len(missing))
print("Invalid annotations:", len(invalid))