# PPE Detection Alert System (YOLOv11)

A real-time **construction safety monitoring system** that detects Personal Protective Equipment (PPE) compliance using a **YOLOv11-based computer vision model**.

The system processes live camera feeds, identifies safety violations such as missing helmets or safety vests, and automatically sends an **email alert with an evidence frame** when a violation is detected.

This project demonstrates a **complete end-to-end AI pipeline**, including dataset preparation, model training, real-time inference, and a live monitoring dashboard.

---

# Demo

### Live Detection Dashboard

![Dashboard](assets/dashboard.png)

### Email Alert Example

![Email Alert](assets/email-alert.png)

---

# Features

* Real-time PPE detection using **YOLOv11**
* Detection of construction safety equipment including:

  * Hardhat
  * Safety Vest
  * Mask
  * Person
  * Machinery
  * Vehicle
* Live monitoring dashboard built using **Flask**
* Automatic email alert when a safety violation occurs
* Captured frame attached as evidence in the alert email
* Real-time detection statistics displayed on screen

---

# Tech Stack

### Runtime / Application
- Python
- Flask
- OpenCV
- PyTorch
- YOLOv11 (Ultralytics)

### Data & Training Tools
- Roboflow (Dataset sourcing and management)
- Google Colab (Model training environment)

## Dataset

The model was trained on a **merged dataset of multiple PPE detection datasets totaling 4000+ annotated images**.

The datasets were sourced from **Roboflow Universe** and downloaded using the Roboflow platform for computer vision dataset management.

Dataset preparation steps included:

* Selecting relevant PPE datasets from Roboflow Universe
* Merging datasets to increase training diversity
* Label normalization across different dataset formats
* Data preprocessing and augmentation
* Hyperparameter tuning during training to improve detection performance

---

# Model Details

Model Architecture: **YOLOv11**
Framework: **Ultralytics YOLO**
Training Environment: **Google Colab (GPU)**

The trained model weights used for real-time inference are stored in:

```
models/main.pt
```

---

# Model Training

The training pipeline is available in:

```
notebooks/train_ppe_model.ipynb
```

Training workflow:

1. Dataset preparation
2. YOLOv11 model configuration
3. Model training on GPU
4. Model evaluation
5. Exporting trained weights for inference

---

# System Architecture

## System Architecture

```
Camera Feed
     │
     ▼
YOLOv11 Detection Model
     │
     ▼
Safety Violation Detection Logic
     │
     ▼
Email Alert System
     │
     ▼
Flask Web Dashboard
```


---

# Installation

Clone the repository

```
git clone https://github.com/anshull19/ppe-detection-alert-system.git
```

Navigate into the project directory

```
cd ppe-detection-alert-system
```

Install dependencies

```
pip install -r requirements.txt
```

Run the application

```
python app.py
```

Open the dashboard

```
http://127.0.0.1:5000
```

---

# Project Structure

```
ppe-detection-alert-system
│
├── app.py
├── detection.py
├── requirements.txt
│
├── models
│   └── main.pt
│
├── notebooks
│   └── train_ppe_model.ipynb
│
├── static
├── templates
└── assets
```

---

# Future Improvements

* Multi-camera monitoring support
* Database logging for safety violations
* WebRTC-based low latency streaming
* Cloud deployment for remote monitoring

---

# Author

Anshul Kamble
AI Engineer
GitHub: https://github.com/anshull19
