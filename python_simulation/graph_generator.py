import os
import pandas as pd
import matplotlib.pyplot as plt

LOG_FILE = "data/air_quality_log.csv"
OUTPUT_DIR = "outputs"

def generate_graphs():

    if not os.path.exists(LOG_FILE):
        print("No log file found.")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    df = pd.read_csv(LOG_FILE)

    if len(df) < 2:
        print("Not enough data for graphs.")
        return

    # AQI Graph
    plt.figure(figsize=(10, 5))
    plt.plot(df["AQI"], marker="o")
    plt.title("Air Quality Index Trend")
    plt.xlabel("Reading Number")
    plt.ylabel("AQI")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("outputs/aqi_trend.png")
    plt.close()

    # Temperature Graph
    plt.figure(figsize=(10, 5))
    plt.plot(df["Temperature"], marker="o")
    plt.title("Temperature Trend")
    plt.xlabel("Reading Number")
    plt.ylabel("Temperature (°C)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("outputs/temperature_trend.png")
    plt.close()

    # Humidity Graph
    plt.figure(figsize=(10, 5))
    plt.plot(df["Humidity"], marker="o")
    plt.title("Humidity Trend")
    plt.xlabel("Reading Number")
    plt.ylabel("Humidity (%)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("outputs/humidity_trend.png")
    plt.close()

    print("Graphs generated successfully.")