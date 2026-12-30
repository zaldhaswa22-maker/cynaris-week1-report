import numpy as np

data = np.genfromtxt("data.csv", delimiter=",", skip_header=1)

print("Mean:", np.mean(data, axis=0))
print("Standard Deviation:", np.std(data, axis=0))
print("Correlation:")
print(np.corrcoef(data.T))