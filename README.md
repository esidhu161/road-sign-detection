# 🚦 Road Sign Detection

A deep learning-based road sign detection system using YOLOv5 and Flask. This project detects and classifies road signs in images using a custom-trained YOLOv5 object detection model.

---

## 📋 Project Overview

| Attribute | Details |
|-----------|---------|
| **Type** | Computer Vision / Object Detection |
| **Framework** | YOLOv5 (PyTorch) + Flask (Web App) |
| **Model** | Custom-trained YOLOv5 |
| **Classes** | Traffic Light, Speed Limit, Crosswalk, Stop Sign |

### 🎯 Detected Sign Types

1. **Traffic Light** 🚦
2. **Speed Limit** ⏱️
3. **Crosswalk** 🚶
4. **Stop Sign** 🛑

---

## 🗂️ Project Structure

```
road-sign-detection/
├── app.py                    # Flask web application
├── inference.py              # Model inference script
├── model_loader.py           # YOLOv5 model loader
├── preprocessing.py          # VOC to YOLO label converter
├── train_model.py            # Training setup script
│
├── templates/
│   ├── index.html            # Upload page
│   └── result.html           # Results display page
│
├── static/
│   ├── uploads/              # User uploaded images
│   └── results/              # Annotated result images
│
├── data/
│   ├── images/               # Training images
│   └── labels/               # YOLO format annotations
│
└── yolov5/                   # YOLOv5 repository (cloned)
    ├── runs/train/exp/weights/
    │   └── best.pt          # Trained model weights
    └── ...
```

---

## 🚀 How to Run

### Prerequisites

- Python 3.8+
- pip package manager
- Git (for cloning YOLOv5)

### Step 1: Install Dependencies

```bash
# Install required Python packages
pip install -r yolov5/requirements.txt
pip install flask opencv-python torch
```

### Step 2: Train the Model (Required First)

Before running the web app, you **must** train the model:

```bash
python train_model.py
```

This will:
- Clone YOLOv5 repository
- Install dependencies
- Convert VOC annotations to YOLO format
- Train the model and save weights to `yolov5/runs/train/exp/weights/best.pt`

### Step 3: Run the Web Application

```bash
python app.py
```

### Step 4: Access the Application

Open your browser and navigate to:

```
http://127.0.0.1:5000
```

---

## 💻 Usage Guide

### Web Interface

1. **Open** the application in your browser
2. **Click** "Choose File" to select an image containing road signs
3. **Click** "Detect Signs" to run detection
4. **View** the results with detected signs and confidence scores

### Programmatic Usage

```python
import torch
from model_loader import load_model
from inference import run_inference

# Load model
model = load_model()

# Run inference
predictions = run_inference(model, 'input.jpg', 'output.jpg')
print(predictions)
```

---

## 🔧 Configuration

### Confidence Threshold

Edit `inference.py` to adjust detection sensitivity:

```python
model.conf = 0.05  # Lower = more detections, Higher = stricter
```

### Model Weights Location

```
yolov5/runs/train/exp/weights/best.pt
```

---

## 📦 Key Files

| File | Purpose |
|------|---------|
| [app.py](app.py) | Flask web server & routing |
| [inference.py](inference.py) | Runs YOLOv5 inference on images |
| [model_loader.py](model_loader.py) | Loads custom-trained YOLOv5 model |
| [preprocessing.py](preprocessing.py) | Converts VOC XML to YOLO TXT format |
| [train_model.py](train_model.py) | Sets up YOLOv5 training pipeline |

---

## 🛠️ Tech Stack

- **Backend**: Flask (Python)
- **ML Framework**: PyTorch + YOLOv5
- **Image Processing**: OpenCV
- **Frontend**: HTML + CSS
- **Deployment**: Local development server

---

## 📊 Data Format

### YOLO Annotation Format

```
<class_id> <x_center> <y_center> <width> <height>
```

- `class_id`: 0=trafficlight, 1=speedlimit, 2=crosswalk, 3=stop
- All values normalized (0-1)

---

## ⚠️ Important - Training Required

**You must run training before using the web app:**

```bash
# Step 1: Train the model (this creates best.pt)
python train_model.py

# Step 2: Run the web application
python app.py
```

### Troubleshooting

### Model Not Found
```
Error: yolov5/runs/train/exp/weights/best.pt not found
```
→ Run `python train_model.py` first to generate the weights.

### Port Already in Use
```bash
# Kill existing process
taskkill /F /IM python.exe
# Or run on different port
python app.py --port=5001
```

### CUDA/GPU Issues
If no GPU available, the model will automatically run on CPU.

---

## 📄 License

This project uses YOLOv5 (MIT License). See [yolov5/LICENSE](yolov5/LICENSE) for details.

---

## 🙏 Acknowledgments

- [Ultralytics YOLOv5](https://github.com/ultralytics/yolov5) - State-of-the-art object detection
- [Road Sign Detection Dataset](https://www.kaggle.com/datasets/andrewmvd/road-sign-detection) - Dataset source
