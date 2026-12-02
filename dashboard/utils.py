
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed"


def load_processed_csv(filename, parse_dates=None):
    """Load a processed CSV file from the project's data directory."""

    file_path = DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path, parse_dates=parse_dates)


def load_match_data():
    return load_processed_csv(
        "epl_all_seasons_cleaned.csv",
        parse_dates=["Date"]
    )


def load_league_table():
    return load_processed_csv("epl_league_tables.csv")


def load_team_attacking():
    return load_processed_csv("team_attacking_profiles.csv")


def load_team_defensive():
    return load_processed_csv("team_defensive_profiles.csv")


def load_team_intelligence():
    return load_processed_csv("team_intelligence.csv")


def load_player_contributions():
    return load_processed_csv("player_contributions.csv")


def load_team_dependency():
    return load_processed_csv("team_dependency.csv")


def load_team_season_trends():
    return load_processed_csv("team_season_trends.csv")

def load_scouting_data():
    return load_processed_csv("epl_scouting_data.csv")

def load_team_trend_summary():
    return load_processed_csv("team_trend_summary.csv")
