import pandas as pd
import numpy as np

print("===== DATAFRAME OPERATIONS =====\n")

#Creating DataFrame
data = {
    "Name": ["Rahul", "Anita", "Karan", "Priya"],
    "Age": [21, 22, 20, 23],
    "Marks": [85, 92, 78, 88],
    "Department": ["IT", "CSE", "IT", "ECE"]
}

df = pd.DataFrame(data)

print("Original DataFrame:")
print(df)

#Basic Information
print("\nFirst 2 Rows:")
print(df.head(2))

print("\nLast 2 Rows:")
print(df.tail(2))

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("\nInfo:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# Selecting Columns
print("\nSingle Column:")
print(df["Name"])

print("\nMultiple Columns:")
print(df[["Name", "Marks"]])

# loc[] Operations
print("\nloc[] Example:")
print(df.loc[0])

print("\nSpecific Row and Column using loc:")
print(df.loc[1, "Name"])

print("\nMultiple Rows and Columns using loc:")
print(df.loc[0:2, ["Name", "Marks"]])

# iloc[] Operations
print("\niloc[] Example:")
print(df.iloc[0])

print("\nSpecific Value using iloc:")
print(df.iloc[1, 2])

print("\nMultiple Rows and Columns using iloc:")
print(df.iloc[0:3, 0:2])

# Setting Index
df2 = df.set_index("Name")

print("\nDataFrame after set_index:")
print(df2)

print("\nAccess Row using New Index:")
print(df2.loc["Rahul"])

# Reset Index
df2 = df2.reset_index()

print("\nReset Index:")
print(df2)

# Filtering Data
print("\nStudents with Marks > 80:")
print(df[df["Marks"] > 80])

print("\nMultiple Conditions:")
print(df[(df["Marks"] > 80) & (df["Age"] > 21)])

# Adding New Column
df["Grade"] = ["B", "A", "C", "A"]

print("\nAfter Adding Grade Column:")
print(df)


# Updating Values
df.loc[0, "Marks"] = 95

print("\nAfter Updating Marks:")
print(df)

# Deleting Columns
df_drop = df.drop("Age", axis=1)

print("\nAfter Dropping Age Column:")
print(df_drop)

# Sorting
print("\nSort by Marks Ascending:")
print(df.sort_values(by="Marks"))

print("\nSort by Marks Descending:")
print(df.sort_values(by="Marks", ascending=False))

# Missing Values
df_null = pd.DataFrame({
    "Name": ["Rahul", "Anita", None],
    "Marks": [85, np.nan, 78]
})

print("\nDataFrame with Missing Values:")
print(df_null)

print("\nCheck Null Values:")
print(df_null.isnull())

print("\nCount Null Values:")
print(df_null.isnull().sum())

print("\nFill Null Values:")
print(df_null.fillna(0))

print("\nDrop Null Values:")
print(df_null.dropna())

# GroupBy Operations
emp = pd.DataFrame({
    "Department": ["IT", "IT", "HR", "HR"],
    "Salary": [50000, 60000, 45000, 40000]
})

print("\nGroupBy Mean Salary:")
print(emp.groupby("Department")["Salary"].mean())

# Iterating DataFrame
print("\nIterating Rows:")

for index, row in df.iterrows():
    print(index, row["Name"], row["Marks"])

# Vectorized Operations
df["Marks"] = df["Marks"] + 5

print("\nAfter Adding Bonus Marks:")
print(df)


# Saving CSV
df.to_csv("students_output.csv", index=False)

print("\nCSV File Saved Successfully")

# Reading CSV
new_df = pd.read_csv("students_output.csv")

print("\nReading CSV File:")
print(new_df)

print("\n===== END OF DATAFRAME OPERATIONS =====")