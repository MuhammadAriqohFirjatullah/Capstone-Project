import cv2
import numpy as np

from app_flask import tighten_detection_box


def test_tighten_detection_box_keeps_egg_without_expanding_box():
    image = np.full((220, 220, 3), 255, dtype=np.uint8)
    cv2.ellipse(image, (110, 110), (40, 26), 0, 0, 360, (20, 120, 220), -1)

    original = (60, 70, 170, 170)
    tightened = tighten_detection_box(image, original)

    assert tightened is not None
    assert tightened[0] >= original[0]
    assert tightened[1] >= original[1]
    assert tightened[2] <= original[2]
    assert tightened[3] <= original[3]
    assert (tightened[2] - tightened[0]) < (original[2] - original[0])
    assert (tightened[3] - tightened[1]) < (original[3] - original[1])
