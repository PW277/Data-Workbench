import pandas as pd

df = pd.read_csv("fixtures/sample.csv")

#print(df)
column = df['name']

print(column.name)
print(column.dtype)
print(column.isnull().sum())
print(column.nunique())