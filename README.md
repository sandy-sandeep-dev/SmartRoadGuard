# 🚧 SmartRoadGuard

### AI-Based Road Damage Detection System

SmartRoadGuard is a computer vision project designed to detect road damage such as **potholes and speed breakers** from road images using a trained **YOLOv8 object detection model**.

The project provides a simple **Streamlit web interface** where users can upload a road image and receive an AI-generated detection result along with confidence scores for the detected road damage.

---

## 🎯 Project Objective

Poor road conditions can create safety risks for drivers and passengers. Detecting road damage automatically can help support road-condition monitoring and infrastructure assessment.

SmartRoadGuard aims to provide an AI-based approach for identifying visible road damage from images.

---

## 🚀 Features

* 🕳️ Pothole detection
* 🚧 Speed breaker detection
* 🤖 YOLOv8-based object detection
* 📊 Confidence score for each detection
* 🖼️ Upload road images directly through the web interface
* 🔍 Adjustable detection confidence threshold
* 📱 Streamlit-based user interface
* 📈 Visualized detection results
* 🧪 Image preprocessing and surface-feature experimentation
* 💻 Modular project structure for further development

---

## 🧠 Machine Learning Approach

The primary detection component uses **Ultralytics YOLOv8**.

### Detection Pipeline

```text
Road Image
    ↓
Image Upload
    ↓
YOLOv8 Model
    ↓
Object Detection
    ↓
Pothole / Speed Breaker
    ↓
Bounding Boxes + Confidence Scores
    ↓
Streamlit Results
```

The trained model used by the application is:

```text
models/road_damage_best8.pt
```

---

## 🛠️ Technologies Used

### Programming

* Python

### Machine Learning / Computer Vision

* YOLOv8
* Ultralytics
* OpenCV
* NumPy
* scikit-image
* PyTorch
* Torchvision

### Application

* Streamlit
* Pillow

### Development

* Visual Studio Code
* Git
* GitHub
* Google Colab

---

## 📂 Project Structure

```text
SmartRoadGuard/
│
├── data/                           # Local datasets (not included in GitHub)
│
├── demo/                           # Demo resources
│
├── docs/                           # Project documentation
│   └── project_log.md
│
├── models/
│   └── road_damage_best8.pt        # Trained YOLOv8 model
│
├── notebooks/                      # Experimentation notebooks
│
├── src/
│   ├── preprocessing/
│   │   └── resize_surface_images.py
│   │
│   └── utils/
│       └── test_env.py
│
├── ui/
│   └── app.py                      # Streamlit application
│
├── dataset check.py                # Dataset checking utility
├── day9_surface_feature_extraction.py
├── fix_labels.py                   # Label-processing utility
│
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 📊 Road Surface Feature Experimentation

In addition to the YOLO-based road damage detection component, the project includes experimentation with road-surface classification and feature extraction.

The `day9_surface_feature_extraction.py` script uses:

* OpenCV
* Grayscale image conversion
* Image resizing
* Local Binary Pattern (LBP)
* Histogram-based feature extraction

The current experimentation works with surface categories such as:

```text
Asphalt
Gravel
```

This component is part of the broader exploration toward road-surface understanding and can be extended in future versions.

---

## 🗂️ Dataset

The project uses road-surface and road-damage image datasets for experimentation and YOLO model training.

The raw datasets are **not included in this repository** because they are large and would unnecessarily increase repository size.

Dataset sources used during development include:

* Kaggle road-damage / pothole datasets
* Roboflow datasets
* Road-surface datasets
* Custom road images and experimentation data

The trained model included in this repository is sufficient for running the current Streamlit detection application.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/sandy-sandeep-dev/SmartRoadGuard.git
cd SmartRoadGuard
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

#### Windows

```powershell
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

From the project root:

```bash
streamlit run ui/app.py
```

The Streamlit application will open in your browser.

### Using the application

1. Upload a road image.
2. Adjust the detection confidence threshold if required.
3. Click **Detect Road Damage**.
4. SmartRoadGuard runs the trained YOLOv8 model.
5. The application displays:

   * Original image
   * Detection result
   * Detected road-damage class
   * Confidence score

---

## 📈 Detection Output

For every detected object, the application displays:

```text
Class Name
Confidence Score
Bounding Box
```

For example:

```text
POTHOLE detected
Confidence: 0.87
```

---

## ⚠️ Current Limitations

The current version is primarily an **image-based road-damage detection prototype**.

It does not yet provide:

* Real-time camera/video detection in the deployed interface
* Accurate physical pothole depth measurement
* Real-world GPS-based road mapping
* Road-damage severity estimation
* Automatic road-condition reporting
* Production-scale deployment

Model performance can also vary depending on:

* Image quality
* Lighting conditions
* Camera angle
* Road surface
* Object size
* Dataset diversity

---

## 🔮 Future Improvements

Planned improvements include:

* 🎥 Real-time road-damage detection from video
* 📱 Camera-based detection
* 📍 GPS-based pothole mapping
* 📏 Pothole size and depth estimation
* ⚠️ Road-damage severity classification
* 🚗 Vehicle-speed integration
* 🗺️ Road-condition mapping
* ☁️ Cloud deployment
* 📊 Model performance monitoring
* 🔄 MLOps pipeline for model retraining and deployment

---

## 🧪 Development

SmartRoadGuard was developed through multiple stages of experimentation including:

1. Dataset collection
2. Dataset inspection
3. Image preprocessing
4. Label correction
5. YOLO dataset preparation
6. YOLOv8 model training
7. Model evaluation and experimentation
8. Streamlit application development
9. Local testing

---


# 👤 Author

## Sandeep Kumar

**Artificial Intelligence and Machine Learning Enthusiast**

**LinkedIn**

https://www.linkedin.com/in/sandeep-kumar-79497335a/

**GitHub**

https://github.com/sandy-sandeep-dev

---

⭐ If you found this project helpful, consider giving it a **Star** on GitHub.

## 📜 License

This project is intended primarily for educational, research, and portfolio purposes.

Dataset licenses and usage restrictions remain subject to the original dataset providers.
