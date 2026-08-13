# SmartRoadGuard – Project Log

---

## Day 1 – Environment Setup & Project Initialization

- Installed Python 3.10.x
- Verified Python and pip installation
- Created virtual environment (venv)
- Activated venv successfully
- Installed core libraries (numpy, torch, streamlit, etc.)
- Created initial project folder structure
- Verified environment using a test script

Status: Development environment ready

---

## Day 2 – VS Code Configuration & Environment Verification

- Opened project in VS Code
- Installed Python extension (Microsoft)
- Selected correct Python interpreter (venv)
- Activated venv inside VS Code terminal
- Resolved PowerShell/CMD activation issues
- Verified library versions (OpenCV, Torch, NumPy)

Status: VS Code fully configured and linked with venv

---

## Day 3 – Dataset Research & Strategy Finalization

- Analyzed project data requirements
- Identified three modules:
  - Road surface classification
  - Pothole detection
  - Speed breaker detection
- Reviewed multiple datasets from Kaggle and GitHub
- Finalized **hybrid dataset strategy**:
  - Benchmark datasets for robustness
  - Custom images/videos for real-world adaptation
- Approved datasets:
  - Road surface types (asphalt, gravel)
  - Speed breaker images (custom + GitHub)
  - RDD for pothole detection (planned)

Status: Dataset strategy locked

---

## Day 4 – Dataset Finalization & Organization

- Finalized dataset sources for all modules
- Decided to proceed incrementally with limited data
- Created clean, modular dataset folder structure:
  - surface/
  - pothole/
  - speed_breaker/
  - video_demo/
- Prepared folders for benchmark and custom data
- Avoided premature annotation and preprocessing

Status: Data organization completed, ready for preparation

---

## Day 5 – Data Preparation (Surface Module)

- Added benchmark asphalt and gravel images
- Cropped mixed-surface images correctly
- Verified class separation (asphalt vs gravel)
- Resolved OpenCV installation issues in venv
- Resized surface images to 224×224 for ResNet
- Verified resized images visually
- Created placeholder model file (resnet_surface.pth)
- Updated project log for tracking progress

Status: Surface data prepared, ready for training phase

## Day 6 – Annotation & Dataset Preparation (Pothole Module)

- Attempted local annotation using LabelImg
- Encountered repeated crashes due to Windows + Python + Qt compatibility issues
- Switched to a more stable, industry-accepted tool: Roboflow Annotate
- Created a new Roboflow project:
  - Project Name: SmartRoadGuard_Pothole
  - Project Type: Object Detection
  - Annotation Type: Bounding Boxes
  - Class: pothole
  - License: CC BY 4.0
- Uploaded a small batch of pothole images for controlled annotation
- Annotated all potholes using bounding boxes
- Split dataset appropriately:
  - Training set: 4 images
  - Validation set: 1 image
  - Test set: 0 images (due to small dataset size)
- Generated Dataset Version v1 in Roboflow
- Exported dataset in YOLOv8 format
- Downloaded and extracted YOLO dataset
- Placed dataset into project directory:
  - data/pothole/yolo/
    - train/
    - valid/
    - data.yaml

Status: Pothole dataset annotated, exported, and ready for local YOLOv8 training

## Day 7 – Pothole Detection Model Training & Inference

- Installed Ultralytics YOLOv8 framework inside the Python virtual environment
- Trained a YOLOv8n (nano) object detection model locally using CPU
- Training configuration:
  - Dataset: Roboflow-exported YOLOv8 pothole dataset
  - Training images: 4
  - Validation images: 1
  - Epochs: 20
  - Image size: 640×640
- Training completed successfully with model weights saved automatically
- Best-performing model stored at:
  - runs/detect/train/weights/best.pt
- Performed inference on validation images using trained weights
- Inference pipeline executed end-to-end without runtime errors
- Output predictions generated and saved under:
  - runs/detect/predict/
- No detections observed due to limited dataset size, which is expected at the prototype stage

Status: End-to-end pothole detection pipeline validated successfully

## Day 8 – Road Surface Analysis & Exploratory Data Analysis

Reviewed and analyzed road surface image dataset under data/surface/

Inspected asphalt and gravel categories for texture differences

Verified dataset structure:

data/surface/asphalt/

data/surface/gravel/

Observed smooth and uniform texture patterns in asphalt images

Observed rough, irregular, high-frequency texture in gravel images

Identified lighting variation and shadow effects across samples

Evaluated dataset suitability for texture-based classification

Determined that texture features are more reliable than color features

Planned preprocessing steps:

Image resizing (standard dimensions)

Grayscale conversion

Texture feature extraction (LBP)

Status: Dataset validated for preprocessing and feature extraction phase

