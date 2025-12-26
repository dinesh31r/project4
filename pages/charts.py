import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout="centered")
st.title("📊 Root Growth Charts")

csv_path = "data/simulation.csv"

try:
    df = pd.read_csv(csv_path)
except FileNotFoundError:
    st.warning("No simulation data found. Run simulation first.")
    st.stop()

# ---- Depth vs Thickness ----
st.subheader("Depth vs Thickness")

fig1, ax1 = plt.subplots()
ax1.plot(df["t"], df["thickness"])
ax1.set_xlabel("Growth Progress")
ax1.set_ylabel("Thickness")
st.pyplot(fig1)

# ---- Root Depth Distribution ----
st.subheader("Root Depth Distribution")

fig2, ax2 = plt.subplots()
ax2.hist(df["y"], bins=20)
ax2.set_xlabel("Depth (px)")
ax2.set_ylabel("Frequency")
st.pyplot(fig2)

# ---- Back ----
if st.button("⬅ Back to Output"):
    st.switch_page("pages/output.py")
