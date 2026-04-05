import numpy as np
from neurona import suma_ponderada



def test_neurona_devuelve_valor_entre_0_y_1():
    x = np.array([1.0, 0.0])
    w = np.array([0.5, -0.5])
    b = 0.0

    y = suma_ponderada(x, w, b)

    assert 0.0 <= y <= 1.0