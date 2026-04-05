import numpy as np
from neural_layer import layer 
from funciones_activacion.sigmoid import sigmoid

def test_layer():
    w = np.array([[0.5, -0.5], [-0.5, 0.5]])
    b = np.array([0.0, 0.0])
    x = np.array([1.0, 0.0])
  
    output = layer(x, w, b, sigmoid)  
    assert len(output) == 2