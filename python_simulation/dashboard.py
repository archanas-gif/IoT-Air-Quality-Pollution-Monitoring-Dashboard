import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="Air Quality Monitoring Dashboard",
    layout="wide"
)

st.title("IoT Air Quality & Pollution Monitoring Dashboard")

LOG_FILE = "data/air_quality_log.csv"

if not os.path.exists(LOG_FILE):
    st.warning("No sensor data available.")
    st.stop()

df = pd.read_csv(LOG_FILE)

if len(df) == 0:
    st.warning("No data found.")
    st.stop()

latest = df.iloc[-1]

# ==========================================
# KPI CARDS
# ==========================================

total_readings = len(df)
avg_aqi = round(df["AQI"].mean(), 2)
max_aqi = df["AQI"].max()
emergency_count = len(df[df["Alert"] == "Emergency"])

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Readings", total_readings)

with col2:
    st.metric("Average AQI", avg_aqi)

with col3:
    st.metric("Maximum AQI", max_aqi)

with col4:
    st.metric("Emergency Alerts", emergency_count)

st.divider()

# ==========================================
# LATEST SENSOR READING
# ==========================================

st.subheader("Latest Reading")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric("AQI", latest["AQI"])

with c2:
    st.metric("Temperature (°C)", latest["Temperature"])

with c3:
    st.metric("Humidity (%)", latest["Humidity"])

with c4:
    st.metric("Status", latest["Status"])

# ==========================================
# ALERT PANEL
# ==========================================

st.subheader("Current Alert Status")

if latest["Alert"] == "Emergency":

    st.error(
        "EMERGENCY: Hazardous Air Quality Detected!"
    )

elif latest["Alert"] == "Warning":

    st.warning(
        "WARNING: Poor Air Quality Detected!"
    )

elif latest["Alert"] == "Monitor":

    st.info(
        "Monitor Air Quality Levels."
    )

else:

    st.success(
        "Air Quality is Safe."
    )

st.divider()

# ==========================================
# AQI TREND
# ==========================================

fig_aqi = px.line(
    df,
    y="AQI",
    title="AQI Trend"
)

st.plotly_chart(
    fig_aqi,
    use_container_width=True
)

# ==========================================
# TEMPERATURE TREND
# ==========================================

fig_temp = px.line(
    df,
    y="Temperature",
    title="Temperature Trend"
)

st.plotly_chart(
    fig_temp,
    use_container_width=True
)

# ==========================================
# HUMIDITY TREND
# ==========================================

fig_humidity = px.line(
    df,
    y="Humidity",
    title="Humidity Trend"
)

st.plotly_chart(
    fig_humidity,
    use_container_width=True
)

# ==========================================
# POLLUTION DISTRIBUTION
# ==========================================

st.subheader("Pollution Distribution")

status_count = df["Status"].value_counts().reset_index()
status_count.columns = ["Status", "Count"]

fig_pie = px.pie(
    status_count,
    names="Status",
    values="Count",
    title="Pollution Categories Distribution"
)

st.plotly_chart(
    fig_pie,
    use_container_width=True
)

# ==========================================
# ALERT DISTRIBUTION
# ==========================================

st.subheader("Alert Distribution")

alert_count = df["Alert"].value_counts().reset_index()
alert_count.columns = ["Alert", "Count"]

fig_alert = px.bar(
    alert_count,
    x="Alert",
    y="Count",
    title="Alert Frequency"
)

st.plotly_chart(
    fig_alert,
    use_container_width=True
)

# ==========================================
# RECENT READINGS
# ==========================================

st.subheader("Recent Sensor Readings")

st.dataframe(
    df.tail(20),
    use_container_width=True
)

# ==========================================
# DOWNLOAD REPORT
# ==========================================

pdf_file = "outputs/air_quality_report.pdf"

if os.path.exists(pdf_file):

    with open(pdf_file, "rb") as file:

        st.download_button(
            label="Download Latest PDF Report",
            data=file,
            file_name="air_quality_report.pdf",
            mime="application/pdf"
        )