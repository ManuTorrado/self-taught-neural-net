
from funciones_activacion import sigmoid
from neural_layer import layer
import numpy as np


def compose(f,g):
    def composed_function(x):
        return f(g(x))
    return composed_function

def neural_net_recursive(layers) -> list[float]:
    if len(layers) == 0:
        return lambda x: x
    return compose(layers[-1],  neural_net_recursive(layers[:-1]))
           

