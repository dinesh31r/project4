import streamlit as st
from backend.root_simulator import simulate_roots

st.set_page_config(layout="centered")
st.title("🌱 Vetiver Root Growth Simulator")

soil = st.selectbox("Soil Type", ["sandy", "loamy", "clay"])
moisture = st.slider("Moisture", 0.1, 1.0, 0.5)
nutrients = st.slider("Nutrients", 0.1, 1.0, 0.5)
depth = st.slider("Root Depth", 250, 550, 400)
branches = st.slider("Branches", 3, 7, 5)

preset = st.selectbox("Preset", ["Custom", "Deep Roots", "Wide Roots"])

if preset == "Deep Roots":
    depth, branches = 520, 4
elif preset == "Wide Roots":
    depth, branches = 350, 7

if st.button("🌿 Simulate Growth"):
    st.session_state["segments"] = simulate_roots(
        depth, branches, soil, moisture, nutrients
    )
    st.session_state["soil"] = soil
    st.session_state["moisture"] = moisture
    st.session_state["nutrients"] = nutrients
    st.session_state["depth"] = depth
    st.session_state["branches"] = branches

    st.switch_page("pages/output.py")

