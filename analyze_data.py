import pandas as pd

df = pd.read_csv("All Countries.csv")

print("\n=== First Five Rows ===")
print(df.head())

print("\n=== DataFrame Info ===")
print(df.info())

print("\n=== Summary Statistics ===")
print(df.describe())


print("\n=== Single Row by Label (loc) ===")
print(df.loc[df.index[0]])


print("\n=== Single Row by Position (iloc) ===")
print(df.iloc[0])


print("\n=== Slice of Rows by Label (loc) ===")
print(df.loc[df.index[0]:df.index[4]])


print("\n=== Slice of Rows by Position (iloc) ===")
print(df.iloc[0:5])


column_name = df.columns[0]
print("\n=== Single Column by Name ===")
print(df[column_name].head())

print("\n=== Single Cell (loc) ===")
print(df.loc[df.index[0], column_name])


print("\n=== Filter: Simple Comparison ===")
filter_simple = df[df[column_name] == df[column_name].iloc[0]]
print(filter_simple.head())

print("\n=== Filter: Multiple Conditions (AND) ===")


if len(df.columns) >= 2:
    col_a = df.columns[0]
    col_b = df.columns[1]

    filter_multi = df[(df[col_a] == df[col_a].iloc[0]) & 
                      (df[col_b] == df[col_b].iloc[0])]

    print(filter_multi.head())
else:
    print("(Not enough columns for multiple-condition filter)")


print("\n=== Adding New Column ===")
new_col_name = "New_Column_Copy"
df[new_col_name] = df[column_name]
print(df.head())

print("\n=== Removing Column ===")
df = df.drop(columns=[new_col_name])
print("Remaining columns:", df.columns.tolist())


categorical_col = df.columns[0]
numeric_col = None

for col in df.columns:
    if pd.api.types.is_numeric_dtype(df[col]):
        numeric_col = col
        break

if numeric_col:
    print("\n=== GroupBy Result ===")
    result = df.groupby(categorical_col)[numeric_col].mean()
    print(result)
else:
    print("\n(No numeric column found for groupby)")