🧠 Brain Tumor Detection & Classification Web Portal
An end-to-end medical deep learning web application that utilizes a custom Convolutional Neural Network (CNN) to detect and classify brain tumors from MRI scans. The system features a secure user authentication portal and provides real-time diagnostic analysis with visual confidence metrics.

🚀 Key Features
Multi-Class AI Classification: Automatically detects and categorizes MRI scans into four distinct classes: Glioma, Meningioma, Pituitary Tumor, or No Tumor.
Secure Medical Portal: Built-in Login & Registration framework utilizing a lightweight local JSON database to simulate restricted clinical access controls.
Optimized Image Processing Pipeline: Automated cropping, RGB channel alignment, and spatial normalization scaled down to an efficient 
80
×
80
 pixel density layout.
Modern Web Interface: Sleek, high-performance UI featuring a real-time analysis spinner, systematic execution divider blocks, and visual confidence bar monitors.
🛠️ Tools & Technologies Used
Language: Python 3.12
Deep Learning Framework: TensorFlow 2.15+ / Keras (API)
Frontend Web Dashboard: Streamlit
Computer Vision & Array Math: Pillow (PIL), NumPy
Local Database Storage: JSON, Python Native OS Module
📊 Performance & Architecture
The underlying model uses a multi-layer Sequential Convolutional Neural Network:

Feature Extraction: Alternating 2D Convolutional (Conv2D) and Max Pooling (MaxPooling2D) layer blocks using ReLU activations.
Classification Head: A flattened multi-neuron Dense architecture ending in a 4-unit Softmax output activation.
Training Outcome: Optimized using the Adam optimizer and Categorical Crossentropy loss, achieving a peak training accuracy of 99.4% across 10 structured training epochs.
🔧 Installation & Local Setup
1. Clone the Repository
git clone https://github.com
cd brain-tumor-detection-cnn-web-app
2. Install Required Dependencies
Ensure you are running an environment with Python 3.12 installed, then install the exact stack:

pip install tensorflow streamlit numpy pillow matplotlib opencv-python
3. Train the Engine (Generate the Model)
Ensure your MRI dataset folders are configured into a local root directory titled /train, then execute the pipeline script:

python train.py
This command will train the neural network weights and automatically generate your final compiled matrix file titled brain_tumor_model.h5.

4. Fire Up the Web Application
Launch the live interactive Streamlit engine server:

streamlit run app1.py
🔒 Default Test Credentials
To instantly bypass the authentication barrier, log in with the primary fallback master keys:

Username: admin
Password: doctor123 (Alternatively, you can tap the "Register New Account" tab to instantly provision a new profile locally.)
⚠️ Disclaimer
This software deployment framework is presented strictly for academic, research, and technical educational demonstration contexts. It is not an officially certified medical diagnostics asset and should never stand as a proxy replacement for professional medical advice or radiologist evaluation.
