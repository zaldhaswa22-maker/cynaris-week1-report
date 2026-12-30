import numpy as np

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

# Broadcasting
print("Broadcasting:", a + 2)

# Vectorised operations
print("Addition:", a + b)
print("Multiplication:", a * b)

# Matrix multiplication
x = np.array([[1, 2], [3, 4]])
y = np.array([[5, 6], [7, 8]])

print("Matrix Multiplication:")
print(np.dot(x, y))
