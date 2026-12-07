import sys
import numpy as np
import pandas as pd
import matplotlib
import seaborn as sns

print("Python:", sys.version)
print("NumPy:", np.__version__)
print("Pandas:", pd.__version__)
print("Matplotlib:", matplotlib.__version__)
print("Seaborn:", sns.__version__)

matrix = np.array([[1, 2], [3, 4]])

print("\nMatrix:")
print(matrix)

print("\nMatrix multiplication:")
print(matrix @ matrix)

data = pd.DataFrame({"x": [1, 2, 3, 4], "y": [2, 4, 6, 8]})

print("\nDataFrame:")
print(data)

print("\nMean:")
print(data.mean())
