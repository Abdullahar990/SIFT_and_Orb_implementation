import json
import os
from pathlib import Path

import matplotlib
import pytest

matplotlib.use("Agg")
import cv2
import numpy as np

HERE = Path(__file__).parent


@pytest.fixture(scope="module")
def nb():
    """Runs the notebook's own code cells and returns its variables."""
    os.chdir(HERE)
    names = {}
    for cell in json.loads((HERE / "SIFT_and_Orb_implementation.ipynb").read_text())["cells"]:
        if cell["cell_type"] == "code":
            exec("".join(cell["source"]), names)
    return names


def test_both_detectors_find_keypoints(nb):
    assert len(nb["sift_kp"]) > 100
    assert 100 < len(nb["kp"]) <= 500  # ORB keeps at most 500 by default
