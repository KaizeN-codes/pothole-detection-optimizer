# 🛣️ Pothole Detection & Priority Optimizer

![Project Banner](assets/banner.png)
> *An Urban Road Maintenance System using Computer Vision & Intelligent Prioritization.*

---

## 📜 Project Overview
**Submitted by:** Aryan Raj & Souritra Mukherjee  
**Supervised by:** Dr. Ajit Noonia  
**Department:** Computer Science and Engineering, Manipal University Jaipur

### 🚩 The Problem
Urban potholes cause vehicle damage, accidents, and traffic delays. Municipalities often rely on **reactive maintenance** (complaint-based), which is inefficient and costly. [cite_start]There is no automated way to prioritize which potholes need urgent fixing based on their impact[cite: 18, 23].

### 💡 Our Solution
We developed a system that not only detects potholes using video footage but also **ranks them for repair** using a custom Priority Scoring Algorithm. [cite_start]This helps civic authorities optimize their limited budgets[cite: 25, 41].

---

## ⚙️ How It Works

The system processes video data through a 5-step pipeline:

1.  [cite_start]**Data Input:** Dashcam/Smartphone video footage + GPS logs[cite: 30].
2.  [cite_start]**Preprocessing:** Frame extraction and blurring (for privacy)[cite: 32].
3.  [cite_start]**Detection:** Identifying potholes using Object Detection (YOLO/Lightweight CV models)[cite: 33].
4.  [cite_start]**Geolocation:** Mapping detections to **OpenStreetMap (OSM)** segments[cite: 37].
5.  [cite_start]**Priority Scoring:** Calculating a repair urgency score for every detected pothole[cite: 41].

### 🧮 The Priority Algorithm
[cite_start]Unlike standard detection models, we implement a decision-support formula to rank repairs[cite: 42]:

$$
Priority = \frac{Traffic \times Severity \times Importance}{Repair Cost}
$$

* **Traffic:** Volume of vehicles on that road segment.
* **Severity:** Size and depth proxy of the pothole.
* **Importance:** Proximity to critical infrastructure (hospitals, schools).
* **Repair Cost:** Estimated resources required.

---

## 📸 Dashboard Demo
*(The system provides a Municipal Admin Interface built with Streamlit)*

![Dashboard Screenshot](assets/dashboard_demo.jpg)
*Above: The interface showing the ranked list of repairs and their geolocation.*

---

## 🚀 How to Run the Project

### Prerequisites
* Python 3.8+
* VS Code (or any terminal)

### Installation
1.  **Clone the repository**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/pothole-detection-optimizer.git](https://github.com/YOUR_USERNAME/pothole-detection-optimizer.git)
    cd pothole-detection-optimizer
    ```

2.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the Application**
    ```bash
    streamlit run app.py
    ```

---

## 🛠️ Tech Stack
* **Language:** Python
* **Dashboard:** Streamlit
* **Data Processing:** Pandas, NumPy
* **Logic:** Custom Priority Scoring Algorithm

---

## 📄 References
[cite_start]Based on the PBL assignment "Pothole Detection & Priority Optimizer".
1.  [cite_start]*Literature Review on Computer Vision Approaches*[cite: 20].
2.  [cite_start]*Crowdsourcing Methods & Sensor Fusion*[cite: 21].
3.  [cite_start]*Transportation Cost-Benefit Analysis Models*[cite: 48].