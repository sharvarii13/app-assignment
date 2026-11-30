"""Experiment 10: NumPy one-dimensional array and array operations."""
import numpy as np

numbers = np.arange(1, 11)
print("Original array:", numbers)
print("First five elements:", numbers[:5])
print("Elements from index 5:", numbers[5:])
print("Sum:", np.sum(numbers))
print("Mean:", np.mean(numbers))
print("Maximum:", np.max(numbers))
print("Minimum:", np.min(numbers))

# Broadcasting: add 5 to every element.
print("After broadcasting (+5):", numbers + 5)
