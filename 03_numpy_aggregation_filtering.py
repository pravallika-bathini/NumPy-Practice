import numpy as np

# Create an array
marks = np.array([45, 67, 89, 34, 90, 72])

# Aggregation
print("Sum:", np.sum(marks))
print("Mean:", np.mean(marks))
print("Median:", np.median(marks))
print("Minimum:", np.min(marks))
print("Maximum:", np.max(marks))
print("Standard deviation:", np.std(marks))

# Sorting
print("Ascending:", np.sort(marks))
print("Descending:", np.sort(marks)[::-1])

# Filtering
print("Marks above 60:", marks[marks > 60])

# Where condition
result = np.where(marks >= 50, "Pass", "Fail")
print(result)
