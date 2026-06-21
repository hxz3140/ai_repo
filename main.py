import numpy as np
import pandas as pd

# NumPy: quick array math
arr = np.array([1, 2, 3, 4, 5])
print("NumPy array:", arr)
print("Mean:", arr.mean())

# Pandas: a small table
df = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie"],
    "score": [85, 92, 78]
})
print("\nDataFrame:")
print(df)
print("\nAverage score:", df["score"].mean())

df = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv")
print(df.head())
print(df.describe())
