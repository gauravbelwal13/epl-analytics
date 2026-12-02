
import sqlite3
from pathlib import Path

DB_DIR = Path("data/external/11footy")

db_path = DB_DIR / "england.premier-league.db"

connection = sqlite3.connect(db_path)

print("\n========== COMPETITIONS ==========")

competitions = connection.execute("""
    SELECT
        competition_id,
        code,
        name,
        country,
        kind,
        first_season
    FROM competitions
    ORDER BY country, name
""").fetchall()

for row in competitions:
    print(row)


print("\n========== PREMIER LEAGUE SEASONS ==========")

seasons = connection.execute("""
    SELECT
        s.season_id,
        s.name AS season_name,
        s.season,
        s.first_match_on,
        s.last_match_on,
        s.teams_count,
        s.status,
        c.name AS competition_name,
        c.code AS competition_code
    FROM seasons s
    JOIN competitions c
        ON s.competition_id = c.competition_id
    WHERE
        LOWER(c.name) LIKE '%premier league%'
        OR LOWER(c.code) LIKE '%premier%'
    ORDER BY s.season
""").fetchall()

for row in seasons:
    print(row)


print("\n========== MATCH COUNTS ==========")

match_counts = connection.execute("""
    SELECT
        s.name AS season,
        COUNT(m.match_id) AS total_matches,
        COUNT(DISTINCT m.home_team_id) AS home_teams,
        COUNT(DISTINCT m.away_team_id) AS away_teams
    FROM seasons s
    JOIN competitions c
        ON s.competition_id = c.competition_id
    LEFT JOIN matches m
        ON m.season_id = s.season_id
    WHERE
        LOWER(c.name) LIKE '%premier league%'
        OR LOWER(c.code) LIKE '%premier%'
    GROUP BY s.season_id, s.name
    ORDER BY s.season
""").fetchall()

for row in match_counts:
    print(row)

connection.close()
