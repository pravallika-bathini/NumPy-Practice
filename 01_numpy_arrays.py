import numpy as np

# 1. Create 1D array
arr1 = np.array([10, 20, 30, 40, 50])
print(arr1)

# 2. Create 2D array
arr2 = np.array([[1, 2, 3], [4, 5, 6]])
print(arr2)

# 3. Array dimensions
print("Dimensions:", arr1.ndim)
print("Shape:", arr1.shape)
print("Size:", arr1.size)

# 4. Create array using arange
arr3 = np.arange(1, 21, 2)
print(arr3)

# 5. Zeros and ones
print(np.zeros((3, 3)))
print(np.ones((3, 3)))
