import pandas as pd

df = pd.read_csv("Stress-Lysis.csv")

print("First 5 rows:\n")
print(df.head())

print("\nColumns:\n")
print(df.columns)

print("\nDataset Info:\n")
print(df.info())
