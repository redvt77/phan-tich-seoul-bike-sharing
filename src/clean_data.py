from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT_DIR / "data" / "raw"
PROCESSED_DIR = ROOT_DIR / "data" / "processed"

INPUT_FILE = RAW_DIR / "SeoulBikeData.csv"
OUTPUT_FILE = PROCESSED_DIR / "seoul_bike_clean.csv"


def clean_data(df):
    """Lam sach du lieu Seoul Bike."""

    # Chuan hoa ten cot
    df.columns = df.columns.str.strip()

    # Chuyen Date sang datetime
    if "Date" in df.columns:
        df["Date"] = pd.to_datetime(
            df["Date"],
            format="%d/%m/%Y",
            errors="coerce"
        )

    # Xoa dong trung lap
    df = df.drop_duplicates()

    # Chuyen cac cot so ve numeric
    for col in df.columns:
        if col != "Date":
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # Xu ly gia tri thieu
    numeric_cols = df.select_dtypes(include="number").columns
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())

    # Loai bo dong khong co ngay hop le
    if "Date" in df.columns:
        df = df.dropna(subset=["Date"])

    # Sap xep theo ngay va gio
    sort_cols = ["Date"]
    if "Hour" in df.columns:
        sort_cols.append("Hour")

    df = df.sort_values(sort_cols).reset_index(drop=True)

    return df


def main():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Khong tim thay file: {INPUT_FILE}"
        )

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(INPUT_FILE, encoding="unicode_escape")
    df_clean = clean_data(df)

    df_clean.to_csv(OUTPUT_FILE, index=False)

    print("Lam sach du lieu thanh cong!")
    print("So dong ban dau:", len(df))
    print("So dong sau lam sach:", len(df_clean))
    print("So gia tri thieu con lai:", df_clean.isnull().sum().sum())
    print("Da luu tai:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
