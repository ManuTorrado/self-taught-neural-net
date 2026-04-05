

# 🧠 Taller: Construcción de una Red Neuronal desde Cero

## Como usar este repositorio

* Proyecto hecho en python
* Manejo de dependencias con UV
* Tests escritos para pytest

Ejemplo para correr un test

``python
 uv run .\test\neurona.test.py
``

---

## 1. Enunciado

El objetivo del presente taller es **comprender y construir una red neuronal artificial desde cero**, desarrollando progresivamente sus componentes fundamentales.

Se espera que al terminar:

* Comprenda el rol de cada componente (pesos, bias, activación)
* Modele una red neuronal simple
* Implemente un proceso de entrenamiento básico

---

## 2. Herramientas

Se utilizará:

* Lenguaje: Python
* Librerías: `numpy` (obligatoria), opcional `matplotlib`

⚠️ Restricción didáctica:
No se permite usar frameworks como TensorFlow, PyTorch, etc.

---

## 3. Consideraciones generales

* Todos los componentes deben implementarse de forma **modular**
* Se recomienda testear cada módulo de forma independiente
* El taller está dividido en **checkpoints obligatorios**

---

# 🔹 PARTE 1 — Neurona artificial

## 4. Ejercicio 1 — Implementación de una neurona

Se pide implementar una función que represente una neurona artificial:

* Entrada: vector ( x )
* Parámetros: pesos ( w ), bias ( b )
* Salida:
  [
  y = f(w \cdot x + b)
  ]

Donde ( f ) es una función de activación (sigmoid o similar)

---

### a) Implementación

Implementar:

* Producto punto
* Suma de bias
* Función de activación

---

### b) Análisis

Responder:

1. ¿Qué ocurre si todos los pesos valen 0?

+ Si todos los pesos son 0, se anula toda la multiplicacion parametro a parametro.
2. ¿Cómo afecta el bias a la salida?
+ Mueve verticalmente a la recta. es ls interseccion con el eje Y
3. ¿Qué rango de valores devuelve la función de activación?
+ la funcion es una sigmoid, asi que esta acotada entre 0 y 1. notacion de intervalo; (0,1)

---

### Checkpoint 1

✔ La neurona devuelve valores correctos para distintas entradas
✔ Se comprende el rol de cada parámetro

---

# 🔹 PARTE 2 — Capas neuronales

## 5. Ejercicio 2 — Construcción de una capa

Se pide extender la neurona a una capa de múltiples neuronas.

---

### a) Implementación

* Entrada: vector ( x )
* Parámetros: matriz de pesos ( W ), vector ( b )
* Salida: vector ( y )

---

### b) Análisis

1. ¿Qué representa cada fila de la matriz de pesos?
+ El peso de cada neurona por capa
2. ¿Qué sucede si se agregan más neuronas a la capa?
+ Cada capa agrega abstraccion y permitimos no-linealidad.
3. ¿Se puede interpretar la capa como una transformación lineal?
+ Si: hasta antes de que agreguemos una funcion activacion.

---

### Checkpoint 2

✔ La capa procesa correctamente vectores de entrada
✔ Se entiende la relación entre dimensiones

---

# 🔹 PARTE 3 — Red neuronal

## 6. Ejercicio 3 — Construcción de una red

Se pide construir una red neuronal de al menos dos capas.

---

### a) Implementación

Encadenar capas de la forma:

```
entrada → capa oculta → capa de salida
```

---

### b) Análisis

1. ¿Qué función cumple la capa oculta?
2. ¿Qué ocurre si no hay función de activación?
3. ¿Qué tipo de problemas puede resolver esta red?

---

### Checkpoint 3

✔ La red produce una salida coherente
✔ Se pueden ejecutar múltiples entradas

---

# 🔹 PARTE 4 — Función de error

## 7. Ejercicio 4 — Definición del error

Se pide definir una función de error que mida la diferencia entre:

* salida esperada ( y )
* salida predicha ( \hat{y} )

---

### a) Implementación

Usar error cuadrático medio:

[
L = \frac{1}{n} \sum (y - \hat{y})^2
]

---

### b) Análisis

1. ¿Qué ocurre cuando el error es 0?
2. ¿Por qué se eleva al cuadrado?
3. ¿Qué problema tendría usar valor absoluto?

---

### Checkpoint 4

✔ Se calcula correctamente el error
✔ Se puede evaluar la red

---

# 🔹 PARTE 5 — Entrenamiento

## 8. Ejercicio 5 — Ajuste de parámetros

Se pide implementar un método básico para ajustar los pesos.

---

### a) Concepto

El objetivo es minimizar el error ajustando:

* pesos ( w )
* bias ( b )

---

### b) Implementación

Implementar una versión simplificada de:

* descenso por gradiente

---

### c) Análisis

1. ¿Qué significa que el modelo “aprenda”?
2. ¿Qué ocurre si la tasa de aprendizaje es muy alta?
3. ¿Qué ocurre si es muy baja?

---

### Checkpoint 5

✔ El error disminuye con iteraciones
✔ La red mejora sus predicciones

---

# 🔹 PARTE 6 — Caso práctico

## 9. Ejercicio 6 — Problema de clasificación

Se pide entrenar la red para resolver un problema simple:

### Opciones:

* AND / OR
* XOR (recomendado)
* Clasificación simple de puntos

---

### a) Análisis

1. ¿Puede resolverse con una sola capa?
2. ¿Qué cambia al agregar más capas?
3. ¿Cómo evoluciona el error?

---

### Checkpoint 6

✔ La red aprende el problema
✔ Se verifican resultados correctos

---

# 🔹 PARTE 7 — Reflexión final

## 10. Preguntas integradoras

1. ¿En qué se diferencia una red neuronal de un algoritmo tradicional?
2. ¿Qué limita la capacidad de la red?
3. ¿Qué ventajas tiene aumentar la profundidad?
4. ¿Qué problemas pueden surgir (overfitting, etc.)?

---

# 🧠 Conclusión del taller

Al finalizar este taller, el alumno debe haber construido:

* Una neurona
* Una capa
* Una red completa
* Un sistema de entrenamiento

Y comprender:

👉 Cómo una red neuronal **aprende a partir de datos**
👉 Cómo se relacionan sus componentes
👉 Cuáles son sus limitaciones

---
