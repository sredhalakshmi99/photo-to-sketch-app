import streamlit as st
import cv2
import numpy as np
from PIL import Image
import io

st.title("Photo to Sketch Converter")

# Upload image
uploaded_file = st.file_uploader("Choose an image", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:

    # Convert uploaded file to numpy array
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)

    # Read image using OpenCV
    image = cv2.imdecode(file_bytes, 1)

    # Convert to grayscale
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Invert image
    inverted_image = 255 - gray_image

    # Blur image
    blurred = cv2.GaussianBlur(inverted_image, (21, 21), 0)

    # Invert blurred image
    inverted_blur = 255 - blurred

    # Create sketch
    sketch = cv2.divide(gray_image, inverted_blur, scale=256.0)

    # Show original image
    st.subheader("Original Image")
    st.image(image, channels="BGR")

    # Show sketch image
    st.subheader("Sketch Image")
    st.image(sketch)
    # Convert sketch to image
    sketch_image = Image.fromarray(sketch)

    # Save image into memory
    buffer = io.BytesIO()
    sketch_image.save(buffer, format="PNG")

    # Download button
    st.download_button(
      label="Download Sketch",
      data=buffer.getvalue(),
      file_name="sketch.png",
      mime="image/png"
    )
