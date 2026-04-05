from neurona import suma_ponderada
from funciones_activacion.escalonada import activacion_escalonada
from clasificadores.compuerta_and import compuerta_and
from clasificadores.compuerta_or import compuerta_or

def compuerta_xor(x,y):
    

    neurona1 = compuerta_or(x,y)
    neurona2 = compuerta_and(x,y)
    
    # XOR = neurona 1 AND NOT neurona2
    output = activacion_escalonada(suma_ponderada(params=[neurona1, neurona2], weights=[1,-1], bias=-0.5))
    
    return activacion_escalonada(output)