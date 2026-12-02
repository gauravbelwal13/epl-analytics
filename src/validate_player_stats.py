
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/processed")

df = pd.read_csv(DATA_DIR / "epl_player_analytics.csv")

print("\n--- DATASET OVERVIEW ---")
print("Rows:", len(df))
print("Columns:", len(df.columns))
print("Unique players:", df["player"].nunique())
print("Seasons:", sorted(df["season"].unique()))

print("\n--- MISSING VALUES ---")
print(df.isnull().sum()[df.isnull().sum() > 0])

print("\n--- DUPLICATE RECORDS ---")
print("Duplicates:", df.duplicated(
    subset=["player", "team", "season"]
).sum())

print("\n--- INVALID VALUES ---")
print("Negative minutes:", (df["minutes"] < 0).sum())
print("Negative goals:", (df["goals"] < 0).sum())
print("Negative assists:", (df["assists"] < 0).sum())

print("\n--- TOP 10 GOALS PER 90 ---")
print(
    df[df["minutes"] >= 900]
    .sort_values("Goals_Per_90", ascending=False)
    [["player", "team", "season", "minutes", "goals", "Goals_Per_90"]]
    .head(10)
    .to_string(index=False)
)
