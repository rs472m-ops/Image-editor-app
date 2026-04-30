## App.py
import streamlit as st
from PIL import Image
import numpy as np

#importing all files as we wrote
from filters import apply_all_filters
from utils import pil_to_cv2, cv2_to_pil, cv2_to_bytes

# Step 1 — Page setup
st.set_page_config(
    page_title = "Image Editor",
    page_icon  = " ",
    layout     = "wide"       # uses full screen width
)

# Step 2 — Page title
st.title("🎨 My Image Editor App")
st.write("Upload any photo — then use the sliders on the left to edit it!")


# Step 3 - sidebar
st.sidebar.title("Filter Controls")
st.sidebar.write("Move the sliders to edit your photo")

#Blur Slider
st.sidebar.subheader(" Blur")
blur_value = st.sidebar.slider(
    "How much blur?",
    min_value = 1,
    max_value = 51,
    value     = 1,
    step      = 2        # goes 1, 3, 5, 7... always odd
)


# Sharpness Slider
st.sidebar.subheader(" Sharpness")
sharp_value = st.sidebar.slider(
    "How sharp?",
    min_value = 0.0,
    max_value = 3.0,
    value     = 0.0,
    step      = 0.1
)

# Brightness Slider
st.sidebar.subheader("Brightness")
brightness_value = st.sidebar.slider(
    "Brighter or darker?",
    min_value = -100,
    max_value = 100,
    value     = 0,       # 0 means no change
    step      = 5
)

#  Contrast Slider 
st.sidebar.subheader("Contrast")
contrast_value = st.sidebar.slider(
    "How much contrast?",
    min_value = 0.5,
    max_value = 3.0,
    value     = 1.0,     # 1.0 means no change
    step      = 0.1
)

# Edge Detection Toggle 
st.sidebar.subheader("Edge Detection")
edge_on = st.sidebar.checkbox(
    "Turn on Edge Detection",
    value = False        # off by default
)

#Grayscale Toggle 
st.sidebar.subheader("Grayscale")
gray_on = st.sidebar.checkbox(
    "Convert to Black & White",
    value = False        # off by default
)


# --- Reset Button ---
# When clicked, refreshes the whole page
# All sliders go back to their default values
st.sidebar.markdown("---")
if st.sidebar.button("🔄 Reset Everything"):
    st.rerun()


# Step 4 — file uploader
uploaded_file = st.file_uploader(
    "Click here to upload a photo",
    type = ["jpg", "jpeg", "png"]
)

# Step 5- Main Logic
if uploaded_file is not None:
    # ── Read the photo the user uploaded 
    original_pil = Image.open(uploaded_file)
    original_cv2 = pil_to_cv2(original_pil)

#Applying all the filters usingg current slider values
    processed_cv2 = apply_all_filters(
        image          = original_cv2,
        blur_val       = blur_value,
        sharp_val      = sharp_value,
        brightness_val = brightness_value,
        contrast_val   = contrast_value,
        edge_on        = edge_on,
        gray_on        = gray_on
    )
    # ── Convert processed image back to PIL for displaying ──
    processed_pil = cv2_to_pil(processed_cv2)

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📷 Your Original Photo")
        st.image(original_pil, use_column_width=True)

    with col2:
        st.subheader("✨ Your Edited Photo")
        st.image(processed_pil, use_column_width=True)

   # Download button
    st.markdown("---")
    image_bytes = cv2_to_bytes(processed_cv2)

    st.download_button(
        label     = "⬇️ Download My Edited Photo",
        data      = image_bytes,
        file_name = "my_edited_photo.png",
        mime      = "image/png"
    )

    st.success("✅ Looking good! Move the sliders on the left to change the effect.")

else:

    # This message shows when no photo is uploaded yet
    st.info("👆 Upload a photo above to get started!")

    # Show a simple guide table
    st.markdown("""
    ### What each filter does:
    | Filter | Effect |
    |--------|--------|
    | 💧 Blur | Makes photo soft and dreamy |
    | 🔪 Sharpness | Makes details crisp and clear |
    | ☀️ Brightness | Makes photo lighter or darker |
    | 🌓 Contrast | Makes colours pop more |
    | ✏️ Edge Detection | Shows only outlines — like a sketch |
    | ⬛ Grayscale | Removes colour — classic B&W look |
    """)






