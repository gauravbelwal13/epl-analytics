
import sqlite3
from pathlib import Path

DATA_DIR = Path("data/external/11footy")

database_files = [
    "england.premier-league.db",
    "players.db",
]

for filename in database_files:
    db_path = DATA_DIR / filename

    print("\n" + "=" * 50)
    print(f"DATABASE: {filename}")

    if not db_path.exists():
        print("Database not found!")
        continue

    connection = sqlite3.connect(db_path)

    tables = connection.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name
    """).fetchall()

    for (table_name,) in tables:
        print(f"\nTABLE: {table_name}")

        columns = connection.execute(
            f'PRAGMA table_info("{table_name}")'
        ).fetchall()

        for column in columns:
            print(f"  {column[1]} ({column[2]})")

    connection.close()
