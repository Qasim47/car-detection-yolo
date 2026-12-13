from pathlib import Path
from collections import Counter

images = Path("dataset/images/train")
labels = Path("dataset/labels/train")

image_files = list(images.glob("*.jpg"))
label_files = list(labels.glob("*.txt"))

class_counts = Counter()
missing_labels = []
empty_labels = []
invalid_labels = []

for image in image_files:
    label = labels / (image.stem + ".txt")

    if not label.exists():
        missing_labels.append(image.name)
        continue

    lines = label.read_text().strip().splitlines()

    if not lines:
        empty_labels.append(image.name)
        continue

    for line in lines:
        values = line.split()

        if len(values) != 5 or values[0] not in ("0", "1"):
            invalid_labels.append((image.name, line))
            continue

        class_counts[values[0]] += 1

print("Total images:", len(image_files))
print("Total label files:", len(label_files))
print("Car annotations:", class_counts["0"])
print("SUV annotations:", class_counts["1"])
print("Missing labels:", len(missing_labels))
print("Empty labels:", len(empty_labels))
print("Invalid annotations:", len(invalid_labels))