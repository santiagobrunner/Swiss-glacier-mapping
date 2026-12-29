"""Spectral indices used by the classical baseline."""

import numpy as np


def ndsi(green: np.ndarray, swir1: np.ndarray, eps: float = 1e-6) -> np.ndarray:
    """Normalised Difference Snow Index: (green - swir1) / (green + swir1).

    For Sentinel-2, green = B3 and swir1 = B11 (resampled to 10 m).
    """
    green = green.astype(np.float32)
    swir1 = swir1.astype(np.float32)
    return (green - swir1) / (green + swir1 + eps)
