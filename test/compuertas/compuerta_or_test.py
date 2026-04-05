from clasificadores.compuerta_or import compuerta_or


def test_doble_verdadero():
    x = 1
    y = 1
    res = compuerta_or(x,y)
    assert res == 1

def test_doble_falso():
    x = 0
    y = 0
    res = compuerta_or(x,y)
    assert res == 0

def test_verdadero_falso():
    x = 1
    y = 0
    res = compuerta_or(x,y)
    assert res == 1

def test_falso_verdadero():
    x = 0
    y = 1
    res = compuerta_or(x,y)
    assert res == 1