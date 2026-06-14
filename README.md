# IoT-Based Air Quality & Pollution Monitoring Dashboard

An IoT-based system that monitors air quality, temperature, and humidity in real time using ESP32 and environmental sensors. The project provides pollution classification, alert generation, cloud monitoring through ThingSpeak, data logging, analytics dashboards, and automated report generation.

## Features

- Real-time AQI monitoring
- Temperature and humidity monitoring
- Pollution level classification
- LED and buzzer alerts
- ThingSpeak cloud integration
- Streamlit analytics dashboard
- CSV data logging
- PDF and text report generation
- Wokwi simulation support

## Technologies Used

- ESP32
- Arduino IDE
- Python
- Streamlit
- ThingSpeak
- Pandas
- Plotly
- ReportLab

## Project Structure

- ESP32 Sensor Monitoring
- Python Simulation
- Cloud Dashboard
- Analytics Dashboard
- Automated Reporting

## How to Run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the monitoring system:
   ```bash
   python main.py
   ```

3. Launch the dashboard:
   ```bash
   python -m streamlit run python_simulation/dashboard.py
   ```

## Future Improvements

- MQTT Integration
- Mobile Notifications
- AI-Based Pollution Prediction
- GPS-Based Pollution Mapping