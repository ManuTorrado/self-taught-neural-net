from clasificadores.compuerta_and import compuerta_and


def test_compuerta_and_doble_verdadero():
    x = 1
    y = 1
    res = compuerta_and(x, y)
    expected = 1
    assert res == expected
    
def test_compuerta_and_doble_falso():
    x = 0
    y = 0
    res = compuerta_and(x, y)
    expected = 0
    assert res == expected
    
def test_compuerta_and_verdadero_falso():
    x = 1
    y = 0
    res = compuerta_and(x, y)
    expected = 0
    assert res == expected


def test_compuerta_and_falso_verdadero():
    x = 0
    y = 1
    res = compuerta_and(x, y)
    expected = 0
    assert res == expected