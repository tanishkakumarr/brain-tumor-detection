import streamlit as st
import tensorflow as tf
from PIL import Image, ImageOps
import numpy as np
import json
import os

# 1. Set Page Configuration
st.set_page_config(page_title="Brain Tumor Detector", page_icon="🧠")

# 2. Database Functions for Users
USER_DB = "users.json"

def load_users():
    if os.path.exists(USER_DB):
        with open(USER_DB, "r") as f:
            return json.load(f)
    return {"admin": "doctor123"}

def save_user(username, password):
    users = load_users()
    users[username] = password
    with open(USER_DB, "w") as f:
        json.dump(users, f)

# 3. Setup Login Session State
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""

# --- LOGIN & REGISTER GATE ---
if not st.session_state.logged_in:
    st.title("🔐 Medical Portal Access")
    tab1, tab2 = st.tabs(["Login", "Register New Account"])
    
    with tab1:
        st.subheader("Login")
        login_user = st.text_input("Username", key="login_user")
        login_pass = st.text_input("Password", type="password", key="login_pass")
        
        if st.button("Sign In"):
            users = load_users()
            if login_user in users and users[login_user] == login_pass:
                st.session_state.logged_in = True
                st.session_state.username = login_user
                st.success("Login successful!")
                st.rerun()
            else:
                st.error("Invalid Username or Password.")
                
    with tab2:
        st.subheader("Create Doctor/Staff Account")
        new_user = st.text_input("Choose Username", key="new_user")
        new_pass = st.text_input("Choose Password", type="password", key="new_pass")
        confirm_pass = st.text_input("Confirm Password", type="password", key="confirm_pass")
        
        if st.button("Register Account"):
            users = load_users()
            if not new_user or not new_pass:
                st.warning("Fields cannot be empty.")
            elif new_user in users:
                st.error("Username already exists!")
            elif new_pass != confirm_pass:
                st.error("Passwords do not match!")
            else:
                save_user(new_user, new_pass)
                st.success("Account created successfully! You can now log in.")
    
    # CRITICAL FIX: Stop script execution here if user is not logged in
    st.stop()

# --- MAIN APP (Runs seamlessly when logged_in is True) ---
with st.sidebar:
    st.write(f"👤 **Logged in as:** {st.session_state.username}")
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.rerun()

st.title("🧠 Brain Tumor Detection")
st.write("Upload an MRI scan to analyze for Glioma, Meningioma, or Pituitary tumors.")

# Load the Model
@st.cache_resource
def load_my_model():
    try:
        return tf.keras.models.load_model('brain_tumor_model.h5')
    except Exception:
        return None

model = load_my_model()

# The File Uploader
file = st.file_uploader("Upload an MRI Scan", type=["jpg", "png", "jpeg"])

if file:
    image = Image.open(file)
    st.image(image, caption="Uploaded MRI Scan", use_container_width=True)
    
    if model is None:
        st.error("Model file not found! Please make sure 'brain_tumor_model.h5' is in your folder.")
    else:
        if st.button("Analyze Scan"):
            with st.spinner("Analyzing..."):
                size = (80, 80)
                image = ImageOps.fit(image.convert("RGB"), size, Image.Resampling.LANCZOS)
                img_array = np.asarray(image)
                img_reshape = img_array[np.newaxis, ...] / 255.0
                
                prediction = model.predict(img_reshape)
                categories = ['Glioma', 'Meningioma', 'No Tumor', 'Pituitary Tumor']
                result = categories[np.argmax(prediction)]
                confidence = np.max(prediction) * 100
                
                st.divider() 
                st.subheader(f"Analysis Result: {result}")
                st.write(f"**Confidence Level:** {confidence:.2f}%")
                st.progress(float(confidence / 100))


                    


