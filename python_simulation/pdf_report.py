from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

import os


def generate_pdf_report(data):

    os.makedirs("outputs", exist_ok=True)

    pdf_path = "outputs/air_quality_report.pdf"

    doc = SimpleDocTemplate(pdf_path)

    styles = getSampleStyleSheet()

    content = []

    title = Paragraph(
        "Air Quality Monitoring Report",
        styles["Title"]
    )

    content.append(title)

    content.append(Spacer(1, 20))

    report_text = f"""
    Timestamp: {data['timestamp']}<br/>
    AQI: {data['aqi']}<br/>
    Temperature: {data['temperature']} °C<br/>
    Humidity: {data['humidity']} %<br/>
    Status: {data['status']}<br/>
    Risk Level: {data['risk']}<br/>
    Alert: {data['alert']}<br/>
    Recommendation: {data['recommendation']}
    """

    content.append(
        Paragraph(
            report_text,
            styles["BodyText"]
        )
    )

    doc.build(content)