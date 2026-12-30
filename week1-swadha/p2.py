import numpy as np

# Broadcasting
a = np.array([1, 2, 3])
print("Broadcasting:", a + 2)

# Vectorised operations
b = np.array([4, 5, 6])
print("Addition:", a + b)
print("Multiplication:", a * b)

# Matrix multiplication
x = np.array([[1, 2], [3, 4]])
y = np.array([[5, 6], [7, 8]])

print("Matrix multiplication:")
print(np.dot(x, y))