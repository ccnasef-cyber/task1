import numpy as np

np.random.seed(42)

X = np.array([[0.6],
              [0.9]])  # shape (2,1)

W1 = np.random.uniform(-0.5, 0.5, (2, 2)) 
W2 = np.random.uniform(-0.5, 0.5, (1, 2)) 


b1 = 0.5
b2 = 0.7

def tanh(x):
    return np.tanh(x)

Z1 = np.dot(W1, X) + b1
A1 = tanh(Z1)

Z2 = np.dot(W2, A1) + b2
A2 = tanh(Z2)

print("Network Output:")
print(A2)