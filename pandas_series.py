"""Experiment 11: Create and manipulate a Pandas Series."""
import numpy as np
import pandas as pd

series = pd.Series(np.random.randint(1, 100, size=10))
print("Original Series:")
print(series)

print("\nElement at index 3:", series[3])
print("\nValues greater than 50:")
print(series[series > 50])

print("\nMean:", series.mean())
print("Median:", series.median())
print("Minimum:", series.min())
print("Maximum:", series.max())
