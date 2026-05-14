import pandas as pd

print("===== SERIES OPERATIONS =====\n")

# Creating Series
s1 = pd.Series([10, 20, 30, 40, 50])

print("Original Series:")
print(s1)

# Creating Series with custom index
s2 = pd.Series([100, 200, 300], index=["a", "b", "c"])

print("\nSeries with Custom Index:")
print(s2)

# Accessing Elements
print("\nAccess using label:")
print(s2["a"])

print("\nAccess using position:")
print(s2[1])


# Slicing
print("\nSlicing:")
print(s1[1:4])

# Mathematical Operations
print("\nAddition:")
print(s1 + 5)

print("\nMultiplication:")
print(s1 * 2)

# Statistical Functions
print("\nMean:")
print(s1.mean())

print("\nMaximum:")
print(s1.max())

print("\nMinimum:")
print(s1.min())

print("\nSum:")
print(s1.sum())

# Conditional Filtering
print("\nValues greater than 25:")
print(s1[s1 > 25])

# Checking Null Values
s3 = pd.Series([1, None, 3, None, 5])

print("\nSeries with Null Values:")
print(s3)

print("\nCheck Null Values:")
print(s3.isnull())

print("\nCount Null Values:")
print(s3.isnull().sum())

# Filling Null Values
print("\nFill Null Values:")
print(s3.fillna(0))

# Dropping Null Values
print("\nDrop Null Values:")
print(s3.dropna())

# Applying Functions
print("\nSquare of values:")
print(s1.apply(lambda x: x**2))

# Sorting
s4 = pd.Series([50, 10, 40, 20])

print("\nOriginal Unsorted Series:")
print(s4)

print("\nSorted Values:")
print(s4.sort_values())

# Value Counts
s5 = pd.Series(["A", "B", "A", "C", "B", "A"])

print("\nValue Counts:")
print(s5.value_counts())

#Iterating Series
print("\nIterating Series:")

for value in s1:
    print(value)

print("\n===== END OF SERIES OPERATIONS =====")