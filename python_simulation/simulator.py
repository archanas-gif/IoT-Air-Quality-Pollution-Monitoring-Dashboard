import random
from datetime import datetime

def classify_aqi(aqi):

    if aqi <= 100:
        return {
            "status": "Good",
            "risk": "Low",
            "alert": "Safe",
            "color": "Green",
            "recommendation": "Air quality is satisfactory.",
            "led": "GREEN",
            "buzzer": "OFF"
        }

    elif aqi <= 200:
        return {
            "status": "Moderate",
            "risk": "Medium",
            "alert": "Monitor",
            "color": "Yellow",
            "recommendation": "Sensitive people should reduce outdoor activity.",
            "led": "YELLOW",
            "buzzer": "OFF"
        }

    elif aqi <= 300:
        return {
            "status": "Poor",
            "risk": "High",
            "alert": "Warning",
            "color": "Orange",
            "recommendation": "Limit outdoor activities.",
            "led": "ORANGE",
            "buzzer": "INTERMITTENT"
        }

    else:
        return {
            "status": "Hazardous",
            "risk": "Critical",
            "alert": "Emergency",
            "color": "Red",
            "recommendation": "Avoid outdoor exposure immediately.",
            "led": "RED",
            "buzzer": "CONTINUOUS"
        }


def generate_sensor_data():

    aqi = random.randint(50, 500)

    temperature = round(random.uniform(20, 40), 1)

    humidity = round(random.uniform(30, 90), 1)

    classification = classify_aqi(aqi)

    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "aqi": aqi,
        "temperature": temperature,
        "humidity": humidity,
        **classification
    }