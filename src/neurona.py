import numpy as np


def multVectorR2(v1: list[float], v2: list[float]):
    a = np.array(v1)
    b = np.array(v2)
    return a * b

# los weights y los params son vectores. invariante: len(weights) == len(params)
def suma_ponderada(weights: list[float], params: list[float], bias:float ):
    prodVectorial = multVectorR2(weights, params)
    return sum(prodVectorial) + bias




