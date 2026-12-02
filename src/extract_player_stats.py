
import sqlite3
from pathlib import Path
import pandas as pd

DB_DIR = Path("data/external/11footy")

epl_db = sqlite3.connect(DB_DIR / "england.premier-league.db")

# Attach the separate player database.
epl_db.execute(
    "ATTACH DATABASE ? AS player_db",
    (str((DB_DIR / "players.db").resolve()),)
)

query = """
SELECT
    s.name AS season,
    pst.player_id AS player_id,
    t.name AS team,
    p.name AS player,
    p.usual_position_group AS position,
    p.birth_date,
    pst.appearances,
    pst.starts,
    pst.minutes,
    pst.goals,
    pst.assists,
    pst.shots,
    pst.shots_on_target,
    pst.key_passes,
    pst.yellow_cards,
    pst.red_cards

FROM player_season_totals pst

JOIN seasons s
    ON pst.season_id = s.season_id

JOIN competitions c
    ON s.competition_id = c.competition_id

JOIN teams t
    ON pst.team_id = t.team_id

JOIN player_db.players p
    ON pst.player_id = p.player_id

WHERE
    c.code = 'PL'
    AND s.name IN (
        '2020-21',
        '2021-22',
        '2022-23',
        '2023-24',
        '2024-25',
        '2025-26'
    )

ORDER BY s.name, t.name, pst.goals DESC
"""

try:
    player_stats = pd.read_sql_query(query, epl_db)

    output_dir = Path("data/processed")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_file = output_dir / "epl_player_season_stats.csv"

    player_stats.to_csv(output_file, index=False)

    print("Player dataset extracted!")
    print("Total records:", len(player_stats))
    print("Unique player IDs:", player_stats["player_id"].nunique())
    print("Unique player names:", player_stats["player"].nunique())
    print("Total columns:", len(player_stats.columns))
    print("Seasons:", sorted(player_stats["season"].unique()))
    print("Saved to:", output_file)

    print("\nSample records:")
    print(player_stats.head(5).to_string(index=False))

finally:
    epl_db.close()
