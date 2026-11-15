from pathlib import Path
import pandas as pd

# Duong dan du lieu
ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT_DIR / "data" / "raw"

BIKE_FILE = RAW_DIR / "SeoulBikeData.csv"


def load_data():
    """Doc du lieu Seoul Bike."""
    if not BIKE_FILE.exists():
        raise FileNotFoundError(
            f"Khong tim thay file: {BIKE_FILE}"
        )

    df = pd.read_csv(BIKE_FILE, encoding="unicode_escape")
    return df


def validate_data(df):
    """Kiem tra tong quan du lieu."""

    print("\n===== THONG TIN DU LIEU =====")
    print("So dong:", df.shape[0])
    print("So cot:", df.shape[1])

    print("\n===== TEN CAC COT =====")
    print(df.columns.tolist())

    print("\n===== KIEU DU LIEU =====")
    print(df.dtypes)

    print("\n===== GIA TRI THIEU =====")
    print(df.isnull().sum())

    print("\n===== SO DONG TRUNG LAP =====")
    print(df.duplicated().sum())

    print("\n===== THONG KE MO TA =====")
    print(df.describe(include="all"))


def main():
    df = load_data()
    validate_data(df)


if __name__ == "__main__":
    main()

