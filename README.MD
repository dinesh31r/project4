Great, thanks for sharing your **original README** 👍
Below is your **UPDATED README**, keeping **your structure and wording**, but **applying ALL new changes** we implemented:

✔ Soil-layer image background
✔ Centered root growth
✔ Roots stop at bedrock
✔ Color roots by soil layer
✔ Image download with parameters
✔ Charts page
✔ Better project structure

I have **not overcomplicated it** and kept it **MCA-friendly**.

---

# 🌱 Vetiver Root Growth Visualizer (Project4)

## 📌 Project Overview

The **Vetiver Root Growth Visualizer** is a simulation-based application that models and visualizes the underground root growth of vetiver plants under different soil and environmental conditions.

The project combines **scientific modeling, data analytics, realistic visualization, and machine learning** to provide an interactive and educational tool.
Root growth is visualized **directly on a soil-layer image**, ensuring biological and visual accuracy.

This project is developed as part of the **MCA curriculum** and demonstrates concepts from:

* Data Visualization
* Python Programming
* Machine Learning
* Docker & Deployment

---

## 🎯 Objectives

* To simulate realistic vetiver root growth patterns
* To analyze the impact of soil type, moisture, and nutrients
* To visualize root–soil interaction using soil layers
* To generate analytical data for further study
* To export simulation results as CSV and image files
* To demonstrate containerized deployment using Docker

---

## 🧠 Features

* 🌿 Realistic curved and branched root visualization
* 🌍 **Exact soil-layer image as background**
* 🌱 **Centered root growth from plant stem**
* 🎨 **Root color varies based on soil layer**
* ⛔ **Roots stop at bedrock (scientifically accurate)**
* 💧 Moisture & nutrient-based simulation
* ⚙️ Preset growth models (Deep Roots, Wide Roots)
* 📊 Root analytics (depth, thickness, number of segments)
* 📁 CSV export of simulation data
* 🖼️ **PNG image download with selected input parameters embedded**
* 📈 Separate charts page for data visualization
* 🤖 Machine learning–based root depth prediction
* 🐳 Dockerized application for easy deployment

---

## 🏗️ Project Structure

```
project4/
├── app_frontend.py              # Streamlit frontend (inputs)
├── backend/
│   └── root_simulator.py        # Core simulation, analytics, ML
├── pages/
│   ├── output.py                # Visualization & image download
│   └── charts.py                # Analytics charts
├── static/
│   └── soil_layers.png          # Soil layer background image
├── data/
│   ├── simulation.csv           # Generated CSV output
│   └── root_simulation.png      # Generated image output
├── Dockerfile                   # Docker configuration
├── requirements.txt             # Python dependencies
└── README.md                    # Project documentation
```

---

## 🧪 Technologies Used

* **Python 3.10+**
* **Streamlit** – UI & multi-page navigation
* **Matplotlib** – Root visualization & image rendering
* **Pandas** – Data handling & CSV export
* **Scikit-learn** – Machine learning (regression model)
* **Docker** – Containerization & deployment

---

## ⚙️ Input Parameters

* Soil Type (Sandy / Loamy / Clay)
* Moisture Level
* Nutrient Level
* Root Depth
* Number of Root Branches

All selected parameters are **displayed on the output image** and included in the downloaded PNG for reproducibility.

---

## ▶️ How to Run the Project (Without Docker)

### 1️⃣ Create virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Run the application

```bash
streamlit run app_frontend.py
```

Open browser:

```
http://localhost:8501
```

---

## 🐳 How to Run Using Docker

### 1️⃣ Build Docker image (one-time)

```bash
docker build -t project4 .
```

### 2️⃣ Run container

```bash
docker run -p 8501:8501 project4
```

Open browser:

```
http://localhost:8501
```

---

## 📊 Output Details

* Root visualization displayed on soil-layer image
* Analytical metrics shown after simulation
* CSV file generated at:

  ```
  data/simulation.csv
  ```
* Annotated image generated and downloadable as:

  ```
  data/root_simulation.png
  ```

---

## 🤖 Machine Learning Component

A **Linear Regression model** predicts root depth based on:

* Moisture level
* Nutrient level

The predicted depth is shown in:

* Pixel units (visual space)
* Approximate real-world units (centimeters)

---

## 🎓 Academic Relevance

This project demonstrates:

* Simulation modeling
* Data analytics
* Image-based scientific visualization
* Machine learning integration
* Root–soil interaction analysis
* Real-world deployment using Docker

---

## 🚀 Future Enhancements

* 3D root visualization
* Real agricultural dataset integration
* Cloud deployment
* Mobile-friendly interface
* Advanced AI-based growth prediction

---

## 👤 Author

**R. Dinesh**
MCA Student

---

## 📜 License

This project is developed for **academic and educational purposes only**.


