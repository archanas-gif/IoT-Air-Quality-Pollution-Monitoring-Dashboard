import os

REPORT_FILE = "outputs/report.txt"

def generate_report(data):

    os.makedirs("outputs", exist_ok=True)

    report = f"""
============================================================
                AIR QUALITY REPORT
============================================================

Timestamp       : {data['timestamp']}

AQI             : {data['aqi']}
Temperature     : {data['temperature']} °C
Humidity        : {data['humidity']} %

Status          : {data['status']}
Risk Level      : {data['risk']}
Alert           : {data['alert']}
Color Code      : {data['color']}

Recommendation  : {data['recommendation']}

LED Status      : {data['led']}
Buzzer Status   : {data['buzzer']}

============================================================
"""

    with open(REPORT_FILE, "w") as file:
        file.write(report)