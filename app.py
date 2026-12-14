import streamlit as st
import tensorflow as tf
import numpy as np
import json
from PIL import Image

# Load the model and class names once, cached so they aren't reloaded on every click
@st.cache_resource
def load_everything():
    model = tf.keras.models.load_model("maize_disease_model.keras")
    with open("class_names.json") as f:
        class_names = json.load(f)
    return model, class_names

model, class_names = load_everything()

# Page text
st.title("Maize Leaf Disease Detector")
st.write("Upload a photo of a maize leaf and the model will predict the disease.")

# The upload box
uploaded = st.file_uploader("Choose a leaf image", type=["jpg", "jpeg", "png"])

if uploaded is not None:
    # Open the uploaded photo, force 3 colour channels, and show it
    image = Image.open(uploaded).convert("RGB")
    st.image(image, caption="Your leaf", use_column_width=True)

    # Preprocess: resize to 128x128, turn into an array, add the batch dimension
    img = image.resize((128, 128))
    img_batch = np.expand_dims(np.array(img), 0)

    # Predict the four class probabilities
    preds = model.predict(img_batch)[0]
    top = int(np.argmax(preds))

    # Show the top answer, then every class with its confidence
    st.success(f"Prediction: {class_names[top]}  ({100*preds[top]:.1f}% confident)")
    for i, name in enumerate(class_names):
        st.write(f"{name}: {100*preds[i]:.1f}%")
