import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import time
import os

from backend.root_simulator import analyze_segments, export_csv, predict_depth

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(layout="centered")
st.title("🌱 Vetiver Root Growth – Simulation Output")

# --------------------------------------------------
# SESSION DATA
# --------------------------------------------------
segments = st.session_state.get("segments")
moisture = st.session_state.get("moisture")
nutrients = st.session_state.get("nutrients")
soil = st.session_state.get("soil")
depth = st.session_state.get("depth")
branches = st.session_state.get("branches")

if segments is None:
    st.warning("No simulation data found. Please run the simulation first.")
    st.stop()

# --------------------------------------------------
# ANALYTICS & CSV
# --------------------------------------------------
metrics = analyze_segments(segments)
csv_path = export_csv(segments)

# --------------------------------------------------
# LOAD SOIL IMAGE
# --------------------------------------------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_PATH = os.path.join(BASE_DIR, "static", "soil_layers.png")

soil_img = mpimg.imread(IMG_PATH)
img_h, img_w = soil_img.shape[:2]

# --------------------------------------------------
# SOIL LAYERS (IMAGE SPACE)
# --------------------------------------------------
ORGANIC_END = int(img_h * 0.12)
TOPSOIL_END = int(img_h * 0.32)
SUBSOIL_END = int(img_h * 0.58)
WEATHERED_END = int(img_h * 0.82)
BEDROCK_START = WEATHERED_END

# --------------------------------------------------
# ROOT DATA MAPPING
# --------------------------------------------------
xs, ys, ts, thicks = zip(*segments)
max_y = max(ys)

CENTER_X = img_w // 2
SPREAD = img_w * 0.18

def map_x(x):
    return int(CENTER_X + (x - 400) / 400 * SPREAD)

def map_y(y):
    return int((y / max_y) * img_h)

# --------------------------------------------------
# ROOT COLOR BY DEPTH
# --------------------------------------------------
def root_color_by_depth(y):
    if y < ORGANIC_END:
        return "#e8f5e9"
    elif y < TOPSOIL_END:
        return "#fff8e1"
    elif y < SUBSOIL_END:
        return "#f5f1dc"
    elif y < WEATHERED_END:
        return "#e6ddc6"
    else:
        return None

# --------------------------------------------------
# DRAW FINAL IMAGE (FOR DISPLAY + DOWNLOAD)
# --------------------------------------------------
fig, ax = plt.subplots(figsize=(img_w / 100, img_h / 100))
ax.imshow(soil_img)
ax.set_xlim(0, img_w)
ax.set_ylim(img_h, 0)

for i in range(len(xs) - 1):
    y_img = map_y(ys[i])
    if y_img >= BEDROCK_START:
        continue

    color = root_color_by_depth(y_img)
    if color is None:
        continue

    x1, x2 = map_x(xs[i]), map_x(xs[i + 1])
    y1, y2 = map_y(ys[i]), map_y(ys[i + 1])

    # outline
    ax.plot([x1, x2], [y1, y2],
            color="#2b1a0f",
            linewidth=thicks[i] + 1.2,
            alpha=0.9)

    # root
    ax.plot([x1, x2], [y1, y2],
            color=color,
            linewidth=thicks[i],
            alpha=1.0)

# --------------------------------------------------
# PARAMETER TEXT ON IMAGE
# --------------------------------------------------
param_text = (
    f"Soil: {soil}\n"
    f"Moisture: {moisture}\n"
    f"Nutrients: {nutrients}\n"
    f"Depth: {depth}\n"
    f"Branches: {branches}"
)

ax.text(
    10, 20,
    param_text,
    fontsize=9,
    color="black",
    bbox=dict(facecolor="white", alpha=0.85, boxstyle="round")
)

ax.axis("off")

# --------------------------------------------------
# SAVE IMAGE FOR DOWNLOAD
# --------------------------------------------------
os.makedirs("data", exist_ok=True)
image_path = "data/root_simulation.png"
plt.savefig(image_path, dpi=150, bbox_inches="tight")
st.pyplot(fig)

# --------------------------------------------------
# DOWNLOAD IMAGE BUTTON
# --------------------------------------------------
with open(image_path, "rb") as img_file:
    st.download_button(
        label="⬇ Download Simulation Image (PNG)",
        data=img_file,
        file_name="vetiver_root_simulation.png",
        mime="image/png"
    )

# --------------------------------------------------
# ANALYTICS
# --------------------------------------------------
st.subheader("📊 Root Analytics")
st.json(metrics)

# --------------------------------------------------
# ML OUTPUT
# --------------------------------------------------
pred_px = predict_depth(moisture, nutrients)
pred_cm = round(pred_px * 0.2, 1)

st.success(f"🤖 Predicted Root Depth (ML): {pred_px} px")
st.info(f"🌱 Approximate Root Depth: {pred_cm} cm")

# --------------------------------------------------
# CSV DOWNLOAD
# --------------------------------------------------
with open(csv_path, "rb") as f:
    st.download_button(
        "⬇ Download Simulation CSV",
        f,
        file_name="root_simulation.csv",
        mime="text/csv"
    )

# --------------------------------------------------
# NAVIGATION
# --------------------------------------------------
col1, col2 = st.columns(2)

with col1:
    if st.button("📊 View Charts"):
        st.switch_page("pages/charts.py")

with col2:
    if st.button("⬅ Back to Simulation"):
        st.switch_page("app_frontend.py")
