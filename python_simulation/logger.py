import csv
import os

LOG_FILE = "data/air_quality_log.csv"

def save_log(data):

    os.makedirs("data", exist_ok=True)

    file_exists = os.path.isfile(LOG_FILE)

    with open(LOG_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Timestamp",
                "AQI",
                "Temperature",
                "Humidity",
                "Status",
                "Risk",
                "Alert"
            ])

        writer.writerow([
            data["timestamp"],
            data["aqi"],
            data["temperature"],
            data["humidity"],
            data["status"],
            data["risk"],
            data["alert"]
        ])