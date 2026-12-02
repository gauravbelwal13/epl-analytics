
from pathlib import Path
import lzma
import shutil

DATA_DIR = Path("data/external/11footy")

files = [
    "england.premier-league.db.xz",
    "players.db.xz",
]

for filename in files:
    source = DATA_DIR / filename
    destination = DATA_DIR / filename.removesuffix(".xz")

    if not source.exists():
        print(f"Missing file: {source}")
        continue

    print(f"Extracting: {filename}")

    with lzma.open(source, "rb") as compressed:
        with destination.open("wb") as extracted:
            shutil.copyfileobj(compressed, extracted)

    print(f"Created: {destination}")
    print(f"Size: {destination.stat().st_size / (1024 * 1024):.2f} MB")

print("\nExtraction completed.")
