from neurona import suma_ponderada
from funciones_activacion.escalonada import activacion_escalonada
def compuerta_and(x, y):
    # OBS: Usamos una funcion activacion escalonada pero mantenemos la linealidad
    
    suma = suma_ponderada(params=[float(x),(y)], weights=[1,1], bias=-1.5)
    return activacion_escalonada(suma)
    