inputs = [[1, 2, 3, 2.5]]

weights = [[0.4, 0.3, 0.9, 0.1],
            [0.5, 0.7, 0.2, 0.8],
            [0.9, 0.1, 0.4, 0.5]]
   
biases = [2, 3, 0.5]

layer_outputs = []  
for neuron_weights, neuron_bias in zip(weights, biases):
    neuron_output = 0
    for n_input, weight in zip(inputs, neuron_weights):
        neuron_output += n_input * weight
    neuron_output += neuron_bias
    layer_outputs.append(neuron_output) 

print(layer_outputs)

''' 
    shape je kao brate nesto gde imas listu u listu i tamo neki brojevit  
    treba naucis i svaki ovu funkciju u numpy
    output = weight * input + bias
    batch je kao input pa kao kolko ima u jedan red
    ako ima 1, lose, 32 odlicno
     
'''