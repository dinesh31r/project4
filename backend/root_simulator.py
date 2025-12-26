import random
import math
import os
import pandas as pd
from sklearn.linear_model import LinearRegression

# -----------------------------
# SOIL MODEL
# -----------------------------
SOIL_FACTOR = {
    "sandy": 1.3,
    "loamy": 1.0,
    "clay": 0.7
}

def compute_soil_factor(soil, moisture, nutrients):
    return SOIL_FACTOR[soil] * (0.5 + moisture) * (0.5 + nutrients)

# -----------------------------
# BEZIER CURVE
# -----------------------------
def bezier(p0, p1, p2, t):
    return (
        (1 - t)**2 * p0[0] + 2*(1 - t)*t*p1[0] + t**2*p2[0],
        (1 - t)**2 * p0[1] + 2*(1 - t)*t*p1[1] + t**2*p2[1]
    )

# -----------------------------
# ROOT SIMULATION (REALISTIC)
# -----------------------------
def simulate_roots(depth, branches, soil, moisture, nutrients):
    factor = compute_soil_factor(soil, moisture, nutrients)
    segments = []

    start = (400, 50)

    for _ in range(branches):
        angle = random.uniform(-0.4, 0.4)
        length = depth * factor * random.uniform(0.8, 1.1)

        p0 = start
        p2 = (
            start[0] + math.sin(angle) * length,
            start[1] + math.cos(angle) * length
        )
        p1 = (
            (p0[0] + p2[0]) / 2 + random.uniform(-30, 30),
            (p0[1] + p2[1]) / 2
        )

        for i in range(35):
            t = i / 35
            x, y = bezier(p0, p1, p2, t)
            thickness = max(1, 5 - t * 4)
            segments.append((x, y, t, thickness))

            # lateral micro roots
            if i % 6 == 0 and t > 0.25:
                side_len = random.uniform(15, 35)
                side_angle = angle + random.choice([-1, 1]) * random.uniform(0.4, 0.8)
                x2 = x + math.sin(side_angle) * side_len
                y2 = y + math.cos(side_angle) * side_len
                segments.append((x2, y2, t + 0.03, 1))

    return segments

# -----------------------------
# ANALYTICS
# -----------------------------
def analyze_segments(segments):
    df = pd.DataFrame(segments, columns=["x", "y", "t", "thickness"])
    return {
        "max_depth": int(df["y"].max()),
        "total_segments": len(df),
        "avg_thickness": round(df["thickness"].mean(), 2)
    }

# -----------------------------
# CSV EXPORT
# -----------------------------
def export_csv(segments, path="data/simulation.csv"):
    os.makedirs("data", exist_ok=True)
    df = pd.DataFrame(segments, columns=["x", "y", "t", "thickness"])
    df.to_csv(path, index=False)
    return path

# -----------------------------
# ML MODEL
# -----------------------------
_ml = LinearRegression()
_X = [[0.3, 0.3], [0.6, 0.6], [0.9, 0.8]]
_y = [220, 360, 520]
_ml.fit(_X, _y)

def predict_depth(moisture, nutrients):
    return int(_ml.predict([[moisture, nutrients]])[0])
