import numpy as np

from glacier.baseline.indices import ndsi


def test_ndsi_known_values():
    green = np.array([0.8, 0.2, 0.5])
    swir1 = np.array([0.2, 0.8, 0.5])
    np.testing.assert_allclose(ndsi(green, swir1), [0.6, -0.6, 0.0], atol=1e-5)


def test_ndsi_range():
    rng = np.random.default_rng(0)
    green, swir1 = rng.random((2, 100))
    values = ndsi(green, swir1)
    assert values.min() >= -1 and values.max() <= 1
