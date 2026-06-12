import tensorflow as tf
from tensorflow.keras import layers, models
import os

# 1. Setup Data Folders
# CHANGE THIS to the exact name of your folder (e.g., 'Training' or 'train')
train_dir = 'Training' 
img_size = (80, 80)
batch_size = 32

# Verify directory exists before starting
if not os.path.exists(train_dir):
    raise FileNotFoundError(f"The directory '{train_dir}' was not found. Please check your folder name.")

# 2. Load the Images (With a 20% validation split to monitor overfitting)
train_ds = tf.keras.utils.image_dataset_from_directory(
    train_dir,
    validation_split=0.2,
    subset="training",
    seed=123,
    image_size=img_size,
    batch_size=batch_size,
    label_mode='categorical'
)

val_ds = tf.keras.utils.image_dataset_from_directory(
    train_dir,
    validation_split=0.2,
    subset="validation",
    seed=123,
    image_size=img_size,
    batch_size=batch_size,
    label_mode='categorical'
)

# 3. Build the CNN Model
model = models.Sequential([
    # Input layer handles rescaling automatically
    layers.Rescaling(1./255, input_shape=(80, 80, 3)),
    
    layers.Conv2D(32, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    
    layers.Conv2D(64, (3, 3), activation='relu'),
    layers.MaxPooling2D((2, 2)),
    
    layers.Flatten(),
    layers.Dense(128, activation='relu'),
    layers.Dense(4, activation='softmax') 
])

model.compile(
    optimizer='adam', 
    loss='categorical_crossentropy', 
    metrics=['accuracy']
)

# 4. Train the Model (Passing the validation data)
print("Starting training...")
model.fit(
    train_ds, 
    validation_data=val_ds, 
    epochs=10
)

# 5. Save the Brain!
# save_format='h5' ensures compatibility with your Streamlit app's load_model function
model.save('brain_tumor_model.h5', save_format='h5')
print("Brain saved successfully as brain_tumor_model.h5")

