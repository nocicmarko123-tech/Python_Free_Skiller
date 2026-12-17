import numpy as np

inputs = [[1, 2, 3, 2.5],
          [2.0, 5.0, -1.0, 2.0],
          [-1.5, 2.7, 3.3, -0.8]]

weights =  [[0.4, 0.3, 0.9, 0.1],
            [0.5, 0.7, 0.2, 0.8],
            [0.9, 0.1, 0.4, 0.5]]
   
biases = [2, 3, 0.5]

weights2 =  [[0.1, -0.14, 0.5],
            [-0.5,0.12, -0.33],
            [-0.44, 0.73, -0.13]]
   
biases2 = [-1, 2, -0.5]

lazer1_outputs = np.dot(inputs, np.array(weights).T) + biases

lazer1_outputs = np.dot(inputs, np.array(weights).T) + biases

lazer2_outputs = np.dot(lazer1_outputs, np.array(weights2).T) + biases2

print(lazer2_outputs)

'''
    inputs = [[1, 2, 3, 2.5],
    [2.0, 5.0, -1.0, 2.0],
    [-1.5, 2.7, 3.3, -0.8]] ovo je batch,
    batch je kao input pa kao kolko ima u jedan red
    to je kao koliko moze da se prikaze ili izracuna u jednom potezu
    Transpose je kao da okrenes matricu, da ti bude kolona red i red kolona
'''