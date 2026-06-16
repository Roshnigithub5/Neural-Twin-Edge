
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
from datetime import datetime
from mongodb import collection

# Page Config
st.set_page_config(
    page_title="Neural Twin Edge",
    layout="wide"
)

# Load Model
model = joblib.load("model.pkl")

# Header
st.title("🚜 Neural Twin Edge")
st.caption("AI-Powered Predictive Maintenance for Heavy Machinery")

st.info(
    "Neural Twin Edge creates a real-time digital twin of industrial machinery and predicts potential failures using Edge AI, helping industries reduce downtime, improve safety, and reduce maintenance costs."
)

# Sidebar
st.sidebar.success("🟢 Edge AI Active")
st.sidebar.info("Digital Twin Monitoring Enabled")
st.sidebar.write("Offline Prediction Supported")

# Input Section
col1, col2 = st.columns(2)

with col1:
    temperature = st.slider("Temperature (°C)", 20, 120, 55)

with col2:
    vibration = st.slider("Vibration Level", 1.0, 10.0, 3.0)

pressure = st.slider("Pressure", 10, 80, 35)

# Prediction
if st.button("Analyze Machine"):

    df = pd.DataFrame({
        "temperature": [temperature],
        "vibration": [vibration],
        "pressure": [pressure]
    })

    prediction = model.predict(df)[0]

    if prediction == 0:
        status = "Healthy"
        score = 95

    elif prediction == 1:
        status = "Warning"
        score = 70

    else:
        status = "Failure Risk"
        score = 35

    failure_prob = max(5, min(95, 100 - score))

    # Save to MongoDB
    collection.insert_one({
        "timestamp": str(datetime.now()),
        "temperature": temperature,
        "vibration": vibration,
        "pressure": pressure,
        "status": status,
        "health_score": score,
        "failure_probability": failure_prob
    })

    # Results
    st.subheader("Prediction Results")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Health Score", f"{score}/100")

    with col2:
        st.metric("Failure Probability", f"{failure_prob}%")

    st.write(f"**Current Status:** {status}")

    # Machine Status
    st.subheader("Machine Status")

    if score < 40:
        st.error("🔴 Critical Failure Risk")

    elif score < 70:
        st.warning("🟠 Maintenance Required")

    else:
        st.success("🟢 Machine Healthy")

    # Recommendations
    st.subheader("Maintenance Recommendations")

    recommendations = []

    if temperature > 80:
        recommendations.append(
            "Inspect cooling system immediately."
        )

    if vibration > 7:
        recommendations.append(
            "Bearing wear suspected. Schedule maintenance."
        )

    if pressure > 50:
        recommendations.append(
            "Check hydraulic system and pressure valves."
        )

    if score < 40:
        recommendations.append(
            "Immediate inspection required to avoid machine failure."
        )

    elif score < 70:
        recommendations.append(
            "Preventive maintenance recommended in the next cycle."
        )

    else:
        recommendations.append(
            "Machine operating within safe limits."
        )

    for rec in recommendations:
        st.warning(rec)

# History Section
st.divider()

st.header("📊 Digital Twin History")

records = list(
    collection.find(
        {},
        {"_id": 0}
    )
)

if records:

    history = pd.DataFrame(records)

    st.dataframe(
        history,
        use_container_width=True
    )

    st.subheader("Health Score Trend")

    fig1 = px.line(
        history,
        y="health_score",
        title="Machine Health Score Over Time"
    )

    st.plotly_chart(
        fig1,
        use_container_width=True
    )

    st.subheader("Failure Probability Trend")

    fig2 = px.line(
        history,
        y="failure_probability",
        title="Failure Probability Over Time"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    st.subheader("Machine Condition Analysis")

    fig3 = px.scatter(
        history,
        x="temperature",
        y="vibration",
        color="status",
        size="health_score",
        title="Machine Condition Map"
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

else:
    st.info(
        "No machine records found. Analyze a machine to start generating data."
    )