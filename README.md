# Breast Cancer Histopathological Image Classification

A deep learning project for classifying breast cancer histopathological images into **8 distinct categories** using three CNN architectures: **DenseNet201**, **InceptionV3**, and **ResNet50**.

---

## 📁 Project Structure

```
├── Breast_Cancer_Histopathological_Image_Classification_DensNet201_InceptionV3_ResNet50.ipynb
├── images_extractorZMP.py       # Extracts and moves images from nested folders
├── Split_Data_80-20.py          # Splits dataset into 80% Train / 20% Test
├── ImageCategorisation.py       # Categorizes images into class folders by filename
└── README.md
```

---

## 🧬 Dataset

The dataset contains breast cancer histopathological images organized into **8 classes**:

| Code | Class |
|------|-------|
| A    | Adenosis |
| F    | Fibroadenoma |
| PT   | Phyllodes Tumor |
| TA   | Tubular Adenoma |
| DC   | Ductal Carcinoma |
| LC   | Lobular Carcinoma |
| MC   | Mucinous Carcinoma |
| PC   | Papillary Carcinoma |

Images are resized to **224×224** pixels and split **80% Train / 20% Test**.

---

## 🛠️ Utility Scripts

### `ImageCategorisation.py`
Reads image filenames (following the `SOB_B_A-14-xxxx` naming convention) and organizes them into class-named subfolders.

```bash
python ImageCategorisation.py
# Enter SOURCE folder path: /path/to/raw_images
# Enter DESTINATION folder path: /path/to/categorised
```

### `images_extractorZMP.py`
Recursively walks a source folder and moves all image files (`.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.tiff`, `.webp`, `.heic`) into a single destination folder, handling filename conflicts automatically.

```bash
python images_extractorZMP.py
# Enter source folder path: /path/to/source
# Enter destination folder path: /path/to/destination
```

### `Split_Data_80-20.py`
Splits a categorized dataset into `Train/` and `Test/` folders with an 80/20 ratio. Automatically resizes images to 224×224.

```bash
python Split_Data_80-20.py
# Enter SOURCE dataset path: /path/to/categorised
# Enter DESTINATION folder path: /path/to/split_dataset
```

---

## 🤖 Models

### 1. Simple CNN (Baseline)
A custom Sequential CNN built from scratch:
- 5 × Conv2D + MaxPooling layers (32 → 512 filters)
- Fully connected layers (512 → 1024 → 8)
- Optimizer: Adam (lr=0.0001)
- Loss: Categorical Crossentropy

### 2. InceptionV3 (Transfer Learning)
- Pretrained InceptionV3 base (ImageNet weights, frozen)
- Custom classification head on top
- K-Fold cross-validation
- Metrics: Accuracy, Precision, Recall, F1-Score, Confusion Matrix

### 3. ResNet50 (Transfer Learning)
- Pretrained ResNet50 base (ImageNet weights)
- Custom classification head
- K-Fold cross-validation
- Full classification report per class

### 4. DenseNet201 (Transfer Learning)
- Pretrained DenseNet201 base (ImageNet weights)
- Custom classification head
- Evaluated with standard classification metrics

---

## ⚙️ Requirements

```bash
pip install tensorflow scikit-learn pandas matplotlib pillow gdown rarfile
```

**Key Dependencies:**
- Python 3.x
- TensorFlow / Keras
- scikit-learn
- NumPy, Pandas
- Matplotlib
- Pillow (PIL)
- gdown (for Google Drive dataset download)

---

## 🚀 Getting Started

### Step 1 — Prepare the Dataset

If starting from raw images:

```bash
# 1. Extract all images into a flat folder
python images_extractorZMP.py

# 2. Categorize into class subfolders
python ImageCategorisation.py

# 3. Split into Train/Test
python Split_Data_80-20.py
```

### Step 2 — Run the Notebook

Open and run `Breast_Cancer_Histopathological_Image_Classification_DensNet201_InceptionV3_ResNet50.ipynb` in **Jupyter Notebook** or **Google Colab**.

The notebook will:
1. Download the pre-processed dataset from Google Drive
2. Train the baseline CNN model
3. Train InceptionV3, ResNet50, and DenseNet201 with transfer learning
4. Evaluate and compare all models
5. Display predictions with actual vs. predicted labels

---

## 📊 Evaluation Metrics

Each model is evaluated using:
- **Accuracy**
- **Precision** (weighted)
- **Recall** (weighted)
- **F1-Score** (weighted)
- **Confusion Matrix**
- **Per-class Classification Report**

---

## 📝 Notes

- The dataset follows the **BreakHis** naming convention: `SOB_<benign/malignant>_<subtype>-<patient_id>-<magnification>-<image_id>.png`
- Images are sourced from the [BreakHis dataset](https://web.inf.ufpr.br/vri/databases/breast-cancer-histopathological-database-breakhis/)
- Google Colab is recommended for GPU-accelerated training
