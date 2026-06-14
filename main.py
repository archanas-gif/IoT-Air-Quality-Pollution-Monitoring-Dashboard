from python_simulation.simulator import generate_sensor_data
from python_simulation.logger import save_log
from python_simulation.graph_generator import generate_graphs
from python_simulation.report_generator import generate_report
from python_simulation.pdf_report import generate_pdf_report
from python_simulation.thingspeak import send_to_thingspeak

import time

while True:

    data = generate_sensor_data()

    save_log(data)

    generate_graphs()

    generate_report(data)

    generate_pdf_report(data)

    send_to_thingspeak(data)

    print("\n" + "=" * 60)
    print("         AIR QUALITY MONITORING REPORT")
    print("=" * 60)

    print(f"Timestamp       : {data['timestamp']}")
    print(f"AQI             : {data['aqi']}")
    print(f"Temperature     : {data['temperature']} °C")
    print(f"Humidity        : {data['humidity']} %")

    print()
    print(f"Status          : {data['status']}")
    print(f"Risk Level      : {data['risk']}")
    print(f"Alert           : {data['alert']}")
    print(f"Color Code      : {data['color']}")

    print()
    print(f"Recommendation  : {data['recommendation']}")

    print(f"LED Status      : {data['led']}")
    print(f"Buzzer Status   : {data['buzzer']}")

    print("=" * 60)

    time.sleep(15)