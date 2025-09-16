import streamlit as st
import numpy as np
from PIL import Image, ImageFilter

st.title("🎨 Blurred Gradient Generator")

# --- Sidebar inputs ---
st.sidebar.header("Settings")
width = st.sidebar.slider("Width (px)", 200, 1000, 600)
height = st.sidebar.slider("Height (px)", 200, 1000, 400)
num_colors = st.sidebar.slider("Number of Colors", 2, 6, 3)
blur_radius = st.sidebar.slider("Blur Radius", 5, 200, 40)
opacity = st.sidebar.slider("Blob Opacity", 0.1, 1.0, 0.6, step=0.05)

# Background color picker
bg_color_hex = st.sidebar.color_picker("Background Color", "#000000")

randomize = st.sidebar.button("Generate New Gradient")


# --- Helper: random color ---
def random_color():
    return np.random.randint(0, 256, size=3)


def hex_to_rgb(h):
    return tuple(int(h[i : i + 2], 16) for i in (1, 3, 5))


# --- Create blurred gradient ---
def create_blurred_gradient(width, height, num_colors, blur_radius, bg_color, opacity):
    # Start with chosen background color
    img_array = np.ones((height, width, 3), dtype=np.float32) * np.array(
        bg_color, dtype=np.float32
    )

    # Add random blobs of color with opacity
    for _ in range(num_colors):
        color = random_color().astype(np.float32)
        center_x, center_y = np.random.randint(0, width), np.random.randint(0, height)
        radius = np.random.randint(min(width, height) // 6, min(width, height) // 2)

        y, x = np.ogrid[:height, :width]
        mask = (x - center_x) ** 2 + (y - center_y) ** 2 <= radius**2

        # Blend: (1 - α) * background + α * color
        img_array[mask] = (1 - opacity) * img_array[mask] + opacity * color

    # Convert to image and blur
    img = Image.fromarray(np.clip(img_array, 0, 255).astype(np.uint8), "RGB")
    img = img.filter(ImageFilter.GaussianBlur(blur_radius))
    return img


# --- Generate ---
bg_color = hex_to_rgb(bg_color_hex)
gradient_image = create_blurred_gradient(
    width, height, num_colors, blur_radius, bg_color, opacity
)

# --- Show ---
st.image(gradient_image, use_container_width=True)
