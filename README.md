# 🧠 Brain Tumor Detection Web Application

An end-to-end Medical Portal Web Application that uses a Convolutional Neural Network (CNN) built in TensorFlow/Keras to analyze brain MRI scans. The application features a secure doctor/staff authentication system and classifies uploaded scans into four distinct categories with real-time confidence scores.

---

## 🚀 Key Features

*   **🔒 Secure Medical Portal Access:** Complete session-state managed system featuring separate Login and Registration gates for medical personnel.
*   **🧠 Deep Learning Diagnostic Engine:** Powered by a Custom 2D Convolutional Neural Network (CNN) that automatically rescales, prepares, and predicts classification states.
*   **⚡ Real-Time Visualization:** Interactive UI components that display dynamic processing spinners, automated scan formatting previews, and progress-bar visual anchors tracking confidence ratings.
*   **🧬 Diagnostic Scope:** Analyzes and flags four distinct conditions:
    *   Glioma Tumor
    *   Meningioma Tumor
    *   Pituitary Tumor
    *   Healthy Scan (No Tumor)

---

## 🛠️ Tech Stack & Architecture

*   **Frontend Interface:** Streamlit (Python Native Web Framework)
*   **Core Deep Learning Engine:** TensorFlow / Keras 3
*   **Image Processing Pipeline:** Pillow (PIL) & NumPy Matrix Rescaling
*   **Database Management:** JSON Local Persistence Engine

---

## 📑 File Repository Blueprint

```text
├── app1.py                   # Main Streamlit Application Script & Portal Gate
├── train.py                  # CNN Deep Learning Architecture & Model Training Pipeline
├── requirements.txt          # Universal System Dependency Blueprint
├── .gitignore                # Active File Filter for Production Controls
└── README.md                 # Interactive Project Documentation Directory
```

---

## 💻 Local Sandbox Installation Guide

Follow these sequential terminal configuration commands to execute a sandboxed environment locally on your workstation:

1. **Clone the Cloud Repository:**
   ```bash
   git clone https://github.com
   cd brain-tumor-detection
   ```

2. **Establish Environment Dependencies:**
   Ensure you have your specific local image dataset directory folders structured (`/Training` and `/Testing`), then run:
   ```bash
   pip install -r requirements.txt
   ```

3. **Train the Neural Model Network:**
   ```bash
   python train.py
   ```

4. **Launch the Portal Interface Environment:**
   ```bash
   streamlit run app1.py
   ```

---

## 🛡️ Production & Security Safeguards

To prevent file-size execution limit blocks on modern cloud hosting frameworks, this system deploys an specialized `.gitignore` strategy. 

*   **Local Image Directories** (`train/`, `test/`) are excluded from raw text storage tracking to optimize project size.
*   **Binary Weights & Framework Assets** (`*.h5`, `*.keras`) are managed independently using a specialized remote model cache system.
*   **Plaintext Local Database Inventories** (`users.json`) are blocked to secure individual credential parameters during active deployment.

---

## ⚖️ Medical Disclaimer

*This application is a proof-of-concept prototype built for educational and research exploration purposes. It is not intended to serve as a primary diagnostic tool or provide clinical medical assessments. All diagnostic metrics should be reviewed independently by an accredited radiologist or healthcare provider.*
