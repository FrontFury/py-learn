# Python Pandas — Complete Examples (Day 25)
# Prepared for: Estiak Ahamed Tasin

import pandas as pd
import numpy as np

# ==========================================
# 1. CREATING PANDAS SERIES
# ==========================================
print("--- 1. Series ---")
print(pd.Series([1, 2, 3, 4, 5]))
print(pd.Series(["Orange", "Banana", "Mango"], index=[1, 2, 3]))
print(pd.Series({"name": "Asabeneh", "country": "Finland", "city": "Helsinki"}))
print(pd.Series(10, index=[1, 2, 3]))
print(pd.Series(np.linspace(5, 20, 5)))


# ==========================================
# 2. CREATING DATAFRAMES
# ==========================================
data = [
    {"Name": "Asabeneh", "Country": "Finland", "City": "Helsinki"},
    {"Name": "David", "Country": "UK", "City": "London"},
    {"Name": "John", "Country": "Sweden", "City": "Stockholm"},
]
df = pd.DataFrame(data)
print("\n--- 2. Initial DataFrame ---")
print(df)


# ==========================================
# 3. MODIFYING DATAFRAME, TYPES & BOOLEAN INDEXING
# ==========================================
df["Weight"] = [74, 78, 69]
df["Height"] = [173, 175, 169]
df["Height"] = df["Height"] * 0.01  # cm to meters
df["BMI"] = [round(w / (h * h), 1) for w, h in zip(df["Weight"], df["Height"])]

df["Birth Year"] = ["1769", "1985", "1990"]
df["Current Year"] = pd.Series(2020, index=[0, 1, 2])
df["Birth Year"] = df["Birth Year"].astype("int")
df["Current Year"] = df["Current Year"].astype("int")
df["Ages"] = df["Current Year"] - df["Birth Year"]

print("\n--- 3. Modified DataFrame ---")
print(df)

print("\n--- Boolean Indexing: Ages > 120 ---")
print(df[df["Ages"] > 120])

print("\n--- Boolean Indexing: Ages < 120 ---")
print(df[df["Ages"] < 120])
