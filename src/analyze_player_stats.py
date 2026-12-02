
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/processed")

player_stats = pd.read_csv(
    DATA_DIR / "epl_player_season_stats.csv"
)

# Preserve player_id as the primary player identifier.

# Calculate per-90 performance metrics.
# Zero-minute records receive NaN, not zero.

valid_minutes = player_stats["minutes"].replace(0, pd.NA)

player_stats["Goals_Per_90"] = (
    player_stats["goals"] / valid_minutes * 90
)

player_stats["Assists_Per_90"] = (
    player_stats["assists"] / valid_minutes * 90
)

player_stats["Shots_Per_90"] = (
    player_stats["shots"] / valid_minutes * 90
)

player_stats["Key_Passes_Per_90"] = (
    player_stats["key_passes"] / valid_minutes * 90
)

# Calculate shot accuracy.
# Missing shots-on-target values remain missing.

player_stats["Shot_Accuracy"] = (
    player_stats["shots_on_target"] /
    player_stats["shots"].replace(0, pd.NA) * 100
)

# Calculate approximate age using season-ending year.

player_stats["birth_date"] = pd.to_datetime(
    player_stats["birth_date"],
    errors="coerce"
)

player_stats["season_end_year"] = (
    player_stats["season"].str[:4].astype(int) + 1
)

player_stats["Age"] = (
    player_stats["season_end_year"]
    - player_stats["birth_date"].dt.year
)

# Save enhanced dataset.

output_file = DATA_DIR / "epl_player_analytics.csv"

player_stats.to_csv(output_file, index=False)

print("Player analytics generated!")
print("Records:", len(player_stats))
print("Columns:", len(player_stats.columns))
print("Unique player IDs:", player_stats["player_id"].nunique())

print("\nTop 10 scorers:")

print(
    player_stats.sort_values(
        "goals", ascending=False
    )[
        ["player_id", "player", "team", "season",
         "goals", "assists", "minutes", "Goals_Per_90"]
    ].head(10).round(2).to_string(index=False)
)
