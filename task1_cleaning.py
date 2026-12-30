import pandas as pd

df = pd.read_csv("taxis.csv")

# 1. Inspect structure
print(df.head()); df.info()

# 2. Find problems
print("Missing values:\n", df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())
print("Zero-distance trips:", (df["distance"] == 0).sum())

# 3. Clean
df = df.drop_duplicates()
df["pickup"] = pd.to_datetime(df["pickup"])
df["dropoff"] = pd.to_datetime(df["dropoff"])
for col in ["payment", "pickup_zone", "dropoff_zone", "pickup_borough", "dropoff_borough"]:
    df[col] = df[col].fillna("Unknown").str.strip()
df = df[(df["distance"] > 0) & (df["dropoff"] > df["pickup"])].copy()

# 4. Prepare for analysis
df["duration_min"] = (df["dropoff"] - df["pickup"]).dt.total_seconds() / 60
df["date"] = df["pickup"].dt.date
df["hour"] = df["pickup"].dt.hour

df.to_csv("taxis_cleaned.csv", index=False)
print("Saved taxis_cleaned.csv with shape", df.shape)
