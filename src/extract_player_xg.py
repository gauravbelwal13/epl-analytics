
import sqlite3
from pathlib import Path
import pandas as pd

DB_DIR = Path("data/external/11footy")
OUTPUT_DIR = Path("data/processed")

conn = sqlite3.connect(DB_DIR / "england.premier-league.db")

conn.execute(
    "ATTACH DATABASE ? AS player_db",
    (str((DB_DIR / "players.db").resolve()),)
)

query = """
SELECT
    s.name AS season,
    sh.player_id,
    p.name AS player,
    t.name AS team,

    COUNT(*) AS total_shots,

    SUM(CASE WHEN sh.result = 'goal' THEN 1 ELSE 0 END) AS goals,

    SUM(sh.xg) AS total_xg,

    SUM(
        CASE WHEN sh.is_penalty = 0 THEN sh.xg ELSE 0 END
    ) AS non_penalty_xg,

    SUM(CASE WHEN sh.xg IS NOT NULL THEN 1 ELSE 0 END)
        AS shots_with_xg,

    SUM(CASE WHEN sh.xg IS NULL THEN 1 ELSE 0 END)
        AS shots_missing_xg,

    SUM(CASE WHEN sh.is_penalty = 1 THEN 1 ELSE 0 END)
        AS penalties

FROM shots sh

JOIN matches m ON sh.match_id = m.match_id
JOIN seasons s ON m.season_id = s.season_id
JOIN teams t ON sh.team_id = t.team_id
JOIN player_db.players p ON sh.player_id = p.player_id

WHERE sh.layer = 'tracked'
  AND s.name IN (
      '2020-21', '2021-22', '2022-23',
      '2023-24', '2024-25', '2025-26'
  )

GROUP BY
    s.name,
    sh.player_id,
    p.name,
    t.name

ORDER BY s.name, total_xg DESC
"""

try:
    player_xg = pd.read_sql_query(query, conn)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    output_file = OUTPUT_DIR / "epl_player_xg.csv"
    player_xg.to_csv(output_file, index=False)

    print("Player xG extraction complete!")
    print("Records:", len(player_xg))
    print("Unique player IDs:", player_xg["player_id"].nunique())
    print("Total shots:", player_xg["total_shots"].sum())
    print("Total goals:", player_xg["goals"].sum())
    print("Saved to:", output_file)

finally:
    conn.close()
