from pathlib import Path
import requests

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

def download_bike_data():
    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00560/SeoulBikeData.csv"
    target = RAW / "SeoulBikeData.csv"

    if target.exists() and target.stat().st_size > 0:
        print(f"File already exists: {target}")
        return

    response = requests.get(url, timeout=60)
    response.raise_for_status()

    target.write_bytes(response.content)

    print(
        f"Downloaded: {target} "
        f"({target.stat().st_size:,} bytes)"
    )
