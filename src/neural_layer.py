import numpy as np


def neural_layer(x: list[float], weights: list[list[float]], bias: list[float]) -> list[float]:
    np_x = np.array(x)
    np_weights = np.array(weights)
    np_bias = np.array(bias)
    
    np_output = np.dot(np_weights, np_x) + np_bias
    
    return np_output.tolist()

def apply_activation_function(layer_output: list[float], activation_function):
    np_layer_output = np.array(layer_output)
    np_activated_output = activation_function(np_layer_output) 
    return np_activated_output.tolist()


# implementacion directa de una capa + activacion
def layer(x, W, b, activation) -> list[float]:
    z = W @ x + b
    return activation(z)