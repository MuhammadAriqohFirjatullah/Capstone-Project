import cv2
import numpy as np

from app_flask import validate_egg_candidate


def test_validate_egg_candidate_accepts_egg_like_shape():
    image = np.full((240, 240, 3), 255, dtype=np.uint8)
    cv2.ellipse(image, (120, 120), (45, 28), 0, 0, 360, (20, 120, 220), -1)

    metrics = validate_egg_candidate(image, (70, 88, 170, 152))

    assert metrics is not None
    assert metrics["diameter_px"] > 0
    assert metrics["ratio"] > 0.3


def test_validate_egg_candidate_rejects_flat_non_egg_blob():
    image = np.full((200, 200, 3), 255, dtype=np.uint8)
    cv2.rectangle(image, (20, 40), (180, 70), (20, 120, 220), -1)

    metrics = validate_egg_candidate(image, (20, 40, 180, 70))

    assert metrics is None



from unittest.mock import MagicMock, patch
from PIL import Image


def test_analyze_image_returns_none_when_no_candidates_pass_validation():
    image = Image.new("RGB", (100, 100), "white")

    mock_model = MagicMock()
    mock_result = MagicMock()
    mock_result.boxes = []
    mock_model.predict.return_value = [mock_result]

    with patch("app_flask.load_model", return_value=mock_model), \
         patch("app_flask.detect_aruco_scale", return_value=None), \
         patch("app_flask.filter_duplicate_boxes", return_value=[]):

        from app_flask import analyze_image

        result = analyze_image(image, persist_result=False)

    assert result is None
