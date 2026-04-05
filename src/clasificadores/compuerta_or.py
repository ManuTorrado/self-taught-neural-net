from neurona import suma_ponderada
from funciones_activacion.escalonada import activacion_escalonada

def compuerta_or(x,y):
    suma = suma_ponderada(params=[x,y], weights=[1,1], bias=0)
    return activacion_escalonada(suma)