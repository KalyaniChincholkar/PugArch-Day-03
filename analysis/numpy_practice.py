
import numpy as np

print("===== NUMPY PRACTICE =====")

# Create a NumPy array
scores = np.array([85, 72, 90, 45, 78, 88, 65, 92])

print("\nArray:", scores)

# Array dimensions and shape
print("Dimensions:", scores.ndim)
print("Shape:", scores.shape)
print("Size:", scores.size)

# Indexing and slicing
print("\nFirst score:", scores[0])
print("First three scores:", scores[:3])

# Mathematical operations
print("\nScores + 5:", scores + 5)
print("Scores - 5:", scores - 5)

# Statistical operations
print("\nAverage:", np.mean(scores))
print("Maximum:", np.max(scores))
print("Minimum:", np.min(scores))
print("Standard Deviation:", np.std(scores))

# Filtering
print("\nScores above 80:", scores[scores > 80])

# Two-dimensional array
matrix = np.array([[10, 20, 30], [40, 50, 60]])

print("\n2D Array:\n", matrix)
print("2D Dimensions:", matrix.ndim)
print("2D Shape:", matrix.shape)

print("\n===== NUMPY COMPLETED =====")