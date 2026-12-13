"""Generator PDF untuk mengunduh tabel Riwayat Prediksi tanaman."""

from datetime import datetime
from io import BytesIO
from typing import Any

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


def generate_prediction_history_pdf(records: list[dict[str, Any]]) -> bytes:
    """Mengonversi daftar riwayat prediksi menjadi dokumen PDF dalam bentuk bytes."""
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        leftMargin=28,
        rightMargin=28,
        topMargin=28,
        bottomMargin=28,
    )

    styles = getSampleStyleSheet()
    elements = [
        Paragraph("PlantClassifier - Riwayat Prediksi Jenis Tanaman (Gaussian Naive Bayes)", styles["Title"]),
        Paragraph(
            f"Dicetak pada: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')} | Kelompok Dainesooo",
            styles["Normal"],
        ),
        Spacer(1, 12),
    ]

    headers = [
        "No",
        "Nitrogen",
        "Fosfor",
        "Kalium",
        "pH",
        "Suhu (C)",
        "Kelembapan (%)",
        "Curah Hujan",
        "Keyakinan",
        "Tanaman",
    ]
    table_data = [headers]

    for idx, row in enumerate(records, start=1):
        table_data.append(
            [
                str(idx),
                str(row.get("Nitrogen", "-")),
                str(row.get("Fosfor", "-")),
                str(row.get("Kalium", "-")),
                str(row.get("pH", "-")),
                str(row.get("Suhu", "-")),
                str(row.get("Kelembapan", "-")),
                str(row.get("Curah Hujan", "-")),
                str(row.get("Keyakinan", "-")),
                str(row.get("Tanaman", "-")),
            ]
        )

    table = Table(table_data, repeatRows=1)
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2E7D32")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("FONTSIZE", (0, 0), (-1, -1), 9),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F1F8E9")]),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#CBD5E1")),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    elements.append(table)

    doc.build(elements)
    buffer.seek(0)
    return buffer.getvalue()
