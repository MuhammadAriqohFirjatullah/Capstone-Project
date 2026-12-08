
import numpy as np

from measurement import detect_marker, empty_row


class FakeDetector:
    def __init__(self, corners, ids):
        self.corners = corners
        self.ids = ids

    def detectMarkers(self, image):
        return self.corners, self.ids, []


def test_detect_marker_returns_none_when_marker_not_found():
    image = np.zeros((200, 200, 3), dtype=np.uint8)
    detector = FakeDetector([], None)

    marker, reason = detect_marker(image, detector)

    assert marker is None
    assert "No ArUco marker detected" in reason


def test_empty_row_marks_image_for_review():
    row = empty_row("uji_telur.jpg", None, "Marker tidak ditemukan")

    assert row["image_name"] == "uji_telur.jpg"
    assert row["measurement_status"] == "NEEDS_REVIEW"
    assert row["review_reason"] == "Marker tidak ditemukan"
    assert row["pixels_per_cm"] == ""
    assert row["egg_diameter_cm"] == ""

from measurement import segment_egg


def test_segment_egg_rejects_non_positive_detection_box():
    image = np.zeros((200, 200, 3), dtype=np.uint8)

    contour, bbox, diameter_px, endpoints, reason = segment_egg(
        image, (100, 100, 80, 150)
    )

    assert contour is None
    assert bbox is None
    assert diameter_px is None
    assert endpoints is None
    assert reason == "Detection box has non-positive dimensions"
