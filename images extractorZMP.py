import os
import shutil

def move_images(src_folder, dest_folder):

    image_extensions = {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".webp", ".heic"}

    os.makedirs(dest_folder, exist_ok=True)

    for root, dirs, files in os.walk(src_folder):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in image_extensions:
                src_path = os.path.join(root, file)
                dest_path = os.path.join(dest_folder, file)

               
                if os.path.exists(dest_path):
                    base, ext = os.path.splitext(file)
                    count = 1
                    while os.path.exists(dest_path):
                        dest_path = os.path.join(dest_folder, f"{base}_{count}{ext}")
                        count += 1

                print(f"Moving: {src_path} → {dest_path}")
                shutil.move(src_path, dest_path)

    print("\n✔ All images moved successfully!")


if __name__ == "__main__":
    source = input("Enter source folder path: ")
    destination = input("Enter destination folder path: ")
    move_images(source, destination)
