import os
import shutil

CLASS_MAP = {
    "A": "Adenosis",
    "F": "Fibroadenoma",
    "PT": "Phyllodes Tumor",
    "TA": "Tubular Adenoma",
    "DC": "Ductal Carcinoma",
    "LC": "Lobular Carcinoma",
    "MC": "Mucinous Carcinoma",
    "PC": "Papillary Carcinoma"
}


def extract_class_from_filename(filename):
    """
    Extract subtype from filename.
    Examples:
        SOB_B_A-14-xxxx
        SOB_M_DC-15-xxxx
        SOB_B_PT-12-xxxx
    """
    try:
        parts = filename.split('_')

        subtype_part = parts[2]

       
        subtype = ""
        for char in subtype_part:
            if char.isalpha():
                subtype += char
            else:
                break

        return CLASS_MAP.get(subtype) 

    except:
        return None


def categorize_images(src_folder, dest_folder):
    os.makedirs(dest_folder, exist_ok=True)

    for root, _, files in os.walk(src_folder):
        for file in files:

            if not file.lower().endswith((".png", ".jpg", ".jpeg", ".bmp", ".tiff", ".webp")):
                continue

            class_name = extract_class_from_filename(file)

            if class_name is None:
                print(f"Skipping unknown class → {file}")
                continue

            src_path = os.path.join(root, file)
            class_folder = os.path.join(dest_folder, class_name)
            os.makedirs(class_folder, exist_ok=True)

            dest_path = os.path.join(class_folder, file)

          
            if os.path.exists(dest_path):
                base, ext = os.path.splitext(file)
                count = 1
                while os.path.exists(dest_path):
                    dest_path = os.path.join(class_folder, f"{base}_{count}{ext}")
                    count += 1

            shutil.copy(src_path, dest_path)
            print(f"Placed → {dest_path}")

    print("\n✔ DONE! All images categorized into class folders.")


if __name__ == "__main__":
    src = input("Enter SOURCE folder path: ")
    dest = input("Enter DESTINATION folder path: ")
    categorize_images(src, dest)
