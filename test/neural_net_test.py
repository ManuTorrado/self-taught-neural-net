from neural_net import neural_net_recursive
from neural_layer import layer


def test_composicion_basica():
    def f1(x):
        return x + 1
    
    def f2(x):
        return x * 2
    
    def f3(x):
        return x - 3

    net = neural_net_recursive([f1, f2, f3])

    # esperado: f3(f2(f1(x)))
    x = 5
    esperado = f3(f2(f1(x)))
    
    assert net(x) == esperado
    
def test_lista_vacia_devuelve_identidad():
    net = neural_net_recursive([])

    assert net(10) == 10
    assert net(-5) == -5
    
def test_una_sola_capa():
    def f(x):
        return x * 10

    net = neural_net_recursive([f])

    assert net(3) == 30
    
    
def test_orden_de_composicion():
    trace = []

    def f1(x):
        trace.append("f1")
        return x + 1

    def f2(x):
        trace.append("f2")
        return x * 2

    def f3(x):
        trace.append("f3")
        return x - 3

    net = neural_net_recursive([f1, f2, f3])
    net(1)

    assert trace == ["f1", "f2", "f3"]