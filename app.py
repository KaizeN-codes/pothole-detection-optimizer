import streamlit as st
import pandas as pd
import numpy as np

# --- PASTED FROM PRIORITY.PY (No more import errors!) ---
def calculate_priority_score(traffic_volume, severity_index, importance_factor, repair_cost):
    """
    Calculates the priority score for pothole repair.
    """
    if repair_cost == 0:
        return 0  # Avoid division by zero
    numerator = traffic_volume * severity_index * importance_factor
    return numerator / repair_cost
# ---------------------------------------------------------

# --- Page Configuration ---
st.set_page_config(page_title="Pothole Priority Optimizer", layout="wide")

# --- Header Section ---
st.title("🛣️ Pothole Detection & Priority Optimizer")
st.markdown("**Project By:** Aryan Raj & Souritra Mukherjee | **Supervisor:** Dr. Ajit Noonia")
st.markdown("---")

# --- Sidebar: Control Panel ---
st.sidebar.header("🔧 Simulation Controls")
st.sidebar.write("Adjust weights to simulate different urban scenarios.")

# --- Mock Data Generation ---
raw_data = [
    {"id": "P001", "location": "Tonk Road (Near Hospital)", "lat": 26.8467, "lon": 75.8123, "traffic": 9, "severity": 8, "importance": 10, "repair_cost": 5000},
    {"id": "P002", "location": "Residential Lane 4", "lat": 26.8500, "lon": 75.8100, "traffic": 3, "severity": 4, "importance": 2, "repair_cost": 2000},
    {"id": "P003", "location": "University Main Gate", "lat": 26.8400, "lon": 75.8200, "traffic": 8, "severity": 5, "importance": 9, "repair_cost": 3000},
    {"id": "P004", "location": "Highway Connector", "lat": 26.8300, "lon": 75.8000, "traffic": 10, "severity": 9, "importance": 7, "repair_cost": 15000},
]

df = pd.DataFrame(raw_data)

# --- Calculating Priority Scores ---
df['Priority Score'] = df.apply(
    lambda x: calculate_priority_score(x['traffic'], x['severity'], x['importance'], x['repair_cost']), 
    axis=1
)

# Sort by Priority Score
sorted_df = df.sort_values(by='Priority Score', ascending=False)

# --- Dashboard Layout ---
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📍 Pothole Map & Severity")
    st.map(sorted_df[['lat', 'lon']])
    st.info("The map visualizes detected potholes. Larger circles would indicate higher severity in a full deployment.")

with col2:
    st.subheader("📋 Ranked Repair List")
    st.caption("Sorted by Priority Algorithm: (Traffic × Severity × Importance) / Cost")
    st.dataframe(sorted_df[['id', 'location', 'Priority Score', 'repair_cost']], hide_index=True, use_container_width=True)

    top_pothole = sorted_df.iloc[0]
    st.error(f"🚨 **Urgent Action Required:** {top_pothole['location']}")
    st.write(f"Reason: High Traffic ({top_pothole['traffic']}) & Importance ({top_pothole['importance']})")

st.markdown("---")
st.caption("PBL Project Submission | Manipal University Jaipur")