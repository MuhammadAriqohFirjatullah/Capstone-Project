from app_flask import build_detail_row


def test_detail_row_omits_diameter_without_valid_marker_scale():
    row = build_detail_row(1, "Kecil", "92.0%", 150.0, None)

    assert row == {"Telur": 1, "Kelas": "Kecil", "Confidence": "92.0%"}


def test_detail_row_includes_cm_diameter_with_marker_scale():
    row = build_detail_row(1, "Kecil", "92.0%", 150.0, 30.0)

    assert row["Diameter"] == "5.00 cm"
