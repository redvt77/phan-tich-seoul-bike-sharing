from pathlib import Path
import requests

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

def download_bike_data():
    url = "https://archive.ics.uci.edu/ml/machine-learning-databases/00560/SeoulBikeData.csv"
    target = RAW / "SeoulBikeData.csv"
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    target.write_bytes(response.content)
    print(f"Downloaded: {target} ({target.stat().st_size:,} bytes)")

if __name__ == "__main__":
    download_bike_data()
    print(
        "Air quality: download AIR_HOUR_2017.csv and AIR_HOUR_2018.csv "
        "from Seoul Open Data Plaza and place them in data/raw/."
    )
