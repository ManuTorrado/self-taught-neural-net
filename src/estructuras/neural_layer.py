from estructuras.neuron import Neuron

class NeuralLayer:
    def __init__(self, neurons: list[Neuron]):
        self.neurons = neurons
    
    def compute_layer_output(self) -> list[float]:
        return [neuron.compute_output() for neuron in self.neurons]
    
    