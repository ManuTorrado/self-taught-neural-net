import numpy as np
from funciones_activacion.sigmoid import sigmoid


def test_sigmoid_en_cero():
    assert np.isclose(sigmoid(0), 0.5)