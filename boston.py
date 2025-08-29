import pandas as pd

# Load dataset
df = pd.read_csv("boston_housing.csv")   # make sure file is in same folder
print(df.head())
# 1. Show first 5 rows
print("\n--- First 5 rows ---")
print(df.head())

# 2. Average house price
print("\n--- Average House Price ---")
print(df["MEDV"].mean())

# 3. Maximum number of rooms
print("\n--- Max rooms per dwelling ---")
print(df["RM"].max())

# 4. Houses with more than 7 rooms
print("\n--- Houses with RM > 7 ---")
print(df[df["RM"] > 7].head())

# 5. Average price per number of rooms
print("\n--- Average price by rooms ---")
print(df.groupby("RM")["MEDV"].mean().head())

# 6. Count houses near Charles River (CHAS=1)
print("\n--- Houses near river ---")
print(df[df["CHAS"] == 1].shape[0])

# 7. Top 5 expensive houses
print("\n--- Top 5 expensive houses ---")
print(df.nlargest(5, "MEDV"))

# 8. Correlation with price
print("\n--- Correlation with MEDV ---")
print(df.corr()["MEDV"].sort_values(ascending=False))
import sqlite3

# Connect in-memory
conn = sqlite3.connect(":memory:")
df.to_sql("boston", conn, index=False, if_exists="replace")

query = "SELECT AVG(MEDV) as avg_price, MAX(RM) as max_rooms FROM boston;"
print(pd.read_sql(query, conn))
