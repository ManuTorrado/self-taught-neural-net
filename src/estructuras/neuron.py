class Neuron:
    def __init__(self, inputs:list[float], weights: list[float], bias:float, activation_function: callable):
        self.weights = weights
        self.bias = bias
        self.params = inputs
        self.activation_function = activation_function
        
    def compute_output(self) -> float:
        weighted_sum = sum(w * p for w, p in zip(self.weights, self.params)) + self.bias
        return self.activation_function(weighted_sum)