import os
import random
import shutil
from PIL import Image


original_data_path = input("Enter SOURCE dataset path: ")
destination_path = input("Enter DESTINATION folder path: ")

classes = [
    d for d in os.listdir(original_data_path)
    if os.path.isdir(os.path.join(original_data_path, d))
]

image_size = (224, 224)

train_ratio = 0.8  # 80% train
test_ratio = 0.2   # 20% test

for split in ['Train', 'Test']:
    for class_name in classes:
        os.makedirs(os.path.join(destination_path, split, class_name), exist_ok=True)


def resize_and_save(src, dst, size):
    try:
        with Image.open(src) as img:
            img = img.resize(size)
            img.save(dst)
    except Exception as e:
        print(f"Error processing {src}: {e}")

def split_dataset(class_name):
    class_path = os.path.join(original_data_path, class_name)
    images = [f for f in os.listdir(class_path)
              if os.path.isfile(os.path.join(class_path, f))]

    random.shuffle(images)

    total_images = len(images)
    train_count = int(train_ratio * total_images)

    train_images = images[:train_count]
    test_images = images[train_count:]

    for img in train_images:
        src = os.path.join(class_path, img)
        dst = os.path.join(destination_path, 'Train', class_name, img)
        resize_and_save(src, dst, image_size)

    for img in test_images:
        src = os.path.join(class_path, img)
        dst = os.path.join(destination_path, 'Test', class_name, img)
        resize_and_save(src, dst, image_size)


print("\nStarting dataset split...\n")

for class_name in classes:
    print(f"Processing class: {class_name}")
    split_dataset(class_name)

print("\n✔ Dataset resized and split completed successfully!")
