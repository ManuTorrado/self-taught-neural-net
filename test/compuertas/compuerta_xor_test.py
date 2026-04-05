from clasificadores.compuerta_xor import compuerta_xor


def test_compuerta_xor_doble_verdadero():
    x = 1
    y = 1
    res = compuerta_xor(x, y)
    expected = 0
    assert res == expected
    
def test_compuerta_xor_doble_falso():
    x = 0
    y = 0
    res = compuerta_xor(x, y)
    expected = 0
    assert res == expected
    
def test_compuerta_xor_verdadero_falso():
    x = 1
    y = 0
    res = compuerta_xor(x, y)
    expected = 1
    assert res == expected


def test_compuerta_xor_falso_verdadero():
    x = 0
    y = 1
    res = compuerta_xor(x, y)
    expected = 1
    assert res == expected