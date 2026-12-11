import numpy as np

# 1. Create an array
arr = np.array([10, 20, 30, 40, 50])

# 2. Indexing
print("First element:", arr[0])
print("Last element:", arr[-1])

# 3. Slicing
print("First three elements:", arr[:3])
print("Elements from index 1 to 3:", arr[1:4])

# 4. 2D array
arr2 = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

# 5. Extract second row
print("Second row:", arr2[1])

# 6. Extract third column
print("Third column:", arr2[:, 2])

# 7. Reshape
arr3 = np.arange(1, 13)
reshaped = arr3.reshape(3, 4)

print("Reshaped array:")
print(reshaped)
