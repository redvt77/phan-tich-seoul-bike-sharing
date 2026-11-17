from pathlib import Path
import pandas as pd

# Thu muc du an
ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT_DIR / "data" / "raw"
PROCESSED_DIR = ROOT_DIR / "data" / "processed"

BIKE_FILE = RAW_DIR / "SeoulBikeData.csv"
AIR_2017_FILE = RAW_DIR / "air_quality_2017.xlsx"
AIR_2018_FILE = RAW_DIR / "air_quality_2018.csv"

OUTPUT_FILE = PROCESSED_DIR / "seoul_bike_air_quality.csv"

# Ten cot co the gap trong file goc tieng Han / tieng Anh.
DATE_ALIASES = [
    "측정일자", "측정일", "날짜", "일자", "date", "측정일시"
]
PM10_ALIASES = [
    "미세먼지", "pm10", "pm_10", "pm 10"
]
PM25_ALIASES = [
    "초미세먼지", "pm2.5", "pm25", "pm_2.5", "pm 2.5"
]


def normalize_name(value):
    """Chuan hoa ten cot de so sanh."""
    return str(value).strip().lower().replace(" ", "").replace("_", "")


def find_column(columns, aliases, label):
    """Tim cot theo danh sach ten cot co the co."""
    normalized = {normalize_name(col): col for col in columns}

    for alias in aliases:
        key = normalize_name(alias)
        if key in normalized:
            return normalized[key]

    # Tim theo tu khoa, vi du ten cot co kem don vi.
    for col in columns:
        name = normalize_name(col)
        for alias in aliases:
            key = normalize_name(alias)
            if key and key in name:
                return col

    raise ValueError(
        f"Khong tim thay cot {label}. Cac cot hien co: {list(columns)}"
    )


def read_air_csv(file_path):
    """Doc CSV thu lan luot cac bang ma pho bien cua du lieu Han Quoc."""
    last_error = None

    for encoding in ["utf-8-sig", "cp949", "euc-kr", "utf-8"]:
        try:
            return pd.read_csv(file_path, encoding=encoding)
        except UnicodeDecodeError as error:
            last_error = error

    raise last_error


def read_air_files():
    """Doc va noi du lieu khong khi nam 2017 va 2018."""
    if not AIR_2017_FILE.exists():
        raise FileNotFoundError(f"Khong tim thay: {AIR_2017_FILE}")
    if not AIR_2018_FILE.exists():
        raise FileNotFoundError(f"Khong tim thay: {AIR_2018_FILE}")

    air_2017 = pd.read_excel(AIR_2017_FILE)
    air_2018 = read_air_csv(AIR_2018_FILE)

    print("Cot file air quality 2017:", air_2017.columns.tolist())
    print("Cot file air quality 2018:", air_2018.columns.tolist())

    # Hai file phai co cau truc cot tuong thich.
    if set(air_2017.columns) != set(air_2018.columns):
        raise ValueError(
            "Hai file air quality co ten cot khac nhau. "
            "Can doi chieu va chuan hoa cot truoc khi ghep.\n"
            f"2017: {air_2017.columns.tolist()}\n"
            f"2018: {air_2018.columns.tolist()}"
        )

    return pd.concat([air_2017, air_2018], ignore_index=True)


def prepare_air_quality(air):
    """Chuan hoa ngay va lay cac chi so PM10, PM2.5."""
    air.columns = air.columns.astype(str).str.strip()

    date_col = find_column(air.columns, DATE_ALIASES, "ngay")
    pm10_col = find_column(air.columns, PM10_ALIASES, "PM10")
    pm25_col = find_column(air.columns, PM25_ALIASES, "PM2.5")

    result = air[[date_col, pm10_col, pm25_col]].copy()
    result.columns = ["Date", "PM10", "PM2.5"]

    # Tu dong chuyen ngay; neu ngay dang dd/mm/yyyy thi dayfirst=True.
    result["Date"] = pd.to_datetime(
        result["Date"], errors="coerce", dayfirst=True
    )

    for col in ["PM10", "PM2.5"]:
        result[col] = pd.to_numeric(result[col], errors="coerce")

    if result["Date"].isna().any():
        bad_count = int(result["Date"].isna().sum())
        raise ValueError(
            f"Co {bad_count} dong khong doc duoc ngay trong air quality. "
            "Can kiem tra dinh dang cot ngay."
        )

    # Khong tu dong lay trung binh neu co nhieu dong cung ngay.
    duplicated_dates = result[result.duplicated("Date", keep=False)]
    if not duplicated_dates.empty:
        examples = (
            duplicated_dates["Date"].dt.strftime("%Y-%m-%d")
            .drop_duplicates().head(10).tolist()
        )
        raise ValueError(
            "Air quality co nhieu dong cho cung mot ngay. "
            "Co the du lieu dang tach theo tram/khu vuc. "
            "Khong nen tu dong tinh trung binh khi chua xac dinh y nghia "
            "cac dong. Vi du ngay bi trung: "
            + ", ".join(examples)
        )

    return result


def load_bike_data():
    """Doc va tao cot ngay cho Seoul Bike."""
    if not BIKE_FILE.exists():
        raise FileNotFoundError(f"Khong tim thay: {BIKE_FILE}")

    bike = pd.read_csv(BIKE_FILE, encoding="unicode_escape")
    bike.columns = bike.columns.astype(str).str.strip()

    if "Date" not in bike.columns or "Hour" not in bike.columns:
        raise ValueError(
            "SeoulBikeData.csv phai co hai cot Date va Hour. "
            f"Cac cot hien co: {bike.columns.tolist()}"
        )

    bike["Date"] = pd.to_datetime(
        bike["Date"], format="%d/%m/%Y", errors="coerce"
    )

    if bike["Date"].isna().any():
        raise ValueError("Co dong Seoul Bike khong doc duoc cot Date.")

    bike["Hour"] = pd.to_numeric(bike["Hour"], errors="coerce")
    if bike["Hour"].isna().any():
        raise ValueError("Cot Hour co gia tri khong hop le.")

    bike["datetime"] = bike["Date"] + pd.to_timedelta(
        bike["Hour"], unit="h"
    )
    return bike


def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

    bike = load_bike_data()
    air_raw = read_air_files()
    air = prepare_air_quality(air_raw)

    # Left join giu lai toan bo cac dong Seoul Bike.
    merged = bike.merge(
        air,
        on="Date",
        how="left",
        validate="many_to_one"
    )

    print("\n===== KET QUA MERGE =====")
    print("So dong Seoul Bike ban dau:", len(bike))
    print("So dong sau merge:", len(merged))
    print("So ngay air quality:", air["Date"].nunique())
    print("So dong thieu PM10:", int(merged["PM10"].isna().sum()))
    print("So dong thieu PM2.5:", int(merged["PM2.5"].isna().sum()))

    if len(merged) != len(bike):
        raise RuntimeError(
            "So dong sau merge thay doi. Kiem tra lai du lieu air quality."
        )

    merged.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")
    print("\nDa luu file:", OUTPUT_FILE)
    print("Luu y: PM10 va PM2.5 la gia tri trung binh NGAY, "
          "duoc gan cho cac gio trong cung ngay; khong phai so do theo gio.")


if __name__ == "__main__":
    main()

