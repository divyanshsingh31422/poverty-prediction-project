import streamlit as st
import numpy as np
from PIL import Image

st.set_page_config(page_title="Poverty Prediction", layout="centered")

st.title("Poverty Prediction using Satellite Imagery")
st.write("Upload a satellite image to analyze poverty indicators")

uploaded_image = st.file_uploader(
    "Upload Satellite Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_image is not None:
    image = Image.open(uploaded_image)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    if st.button("Predict Poverty Level"):
        # ---- TEMP RESULT (model baad me connect karenge)
        st.success("Prediction Result: High Poverty Region")
