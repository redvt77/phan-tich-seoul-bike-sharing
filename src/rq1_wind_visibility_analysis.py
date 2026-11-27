"""Phân tích khám phá RQ1 của TV1: tốc độ gió × tầm nhìn và nhu cầu thuê xe theo giờ.

Chạy lệnh từ thư mục gốc repository:
    python scripts/rq1_wind_visibility_analysis.py

File dữ liệu cần có:
    data/raw/SeoulBikeData.csv
Xuất bảng và biểu đồ vào reports/rq1_tv1_outputs/.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "raw" / "SeoulBikeData.csv"
OUT_DIR = ROOT / "reports" / "rq1_tv1_outputs"
TARGET = "Rented Bike Count"
WIND = "Wind speed (m/s)"
VIS = "Visibility (10m)"
RAIN = "Rainfall(mm)"
SNOW = "Snowfall (cm)"
BOOTSTRAP_N = 2000
SEED = 42
BASE_VIS_THRESHOLD = 1000
SENSITIVITY_THRESHOLDS = [500, 1000, 1500, 2000]


def wind_bins(series):
    """Create three quantile-based wind groups, safely handling tied cut points."""
    codes = pd.qcut(series, q=3, labels=False, duplicates="drop")
    number_of_bins = int(codes.max() + 1) if codes.notna().any() else 0
    labels = ["Low", "Medium", "High"][:number_of_bins]
    return codes.map(dict(enumerate(labels))).astype("category")



def bootstrap_mean_ci(values, n_boot=BOOTSTRAP_N, seed=SEED):
    values = np.asarray(values, dtype=float)
    values = values[np.isfinite(values)]
    if len(values) == 0:
        return np.nan, np.nan, np.nan
    rng = np.random.default_rng(seed)
    means = np.empty(n_boot)
    for i in range(n_boot):
        sample = rng.choice(values, size=len(values), replace=True)
        means[i] = sample.mean()
    return float(values.mean()), float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))


def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}\nPlace SeoulBikeData.csv in data/raw/.")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_PATH, encoding="unicode_escape")
    required = [TARGET, WIND, VIS, RAIN, SNOW]
    missing = [col for col in required if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    for col in required:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    print("Rows/columns:", df.shape)
    print("Giá trị thiếu ở các cột cần dùng:\n", df[required].isna().sum())
    print("Thống kê các biến số:\n", df[required].describe())

    dry = df.loc[(df[RAIN] == 0) & (df[SNOW] == 0)].copy()
    print(f"Dry-weather hourly rows: {len(dry)} / {len(df)} ({len(dry)/len(df):.1%})")
    dry["Wind_Group"] = wind_bins(dry[WIND])
    dry["Visibility_Group"] = np.where(dry[VIS] < BASE_VIS_THRESHOLD, "Low visibility", "Higher visibility")
    dry["Wind_Visibility_Group"] = dry["Wind_Group"].astype(str) + " wind / " + dry["Visibility_Group"]

    summary = dry.groupby("Wind_Visibility_Group", observed=False)[TARGET].agg(
        count="count", mean="mean", median="median", std="std"
    ).reset_index()
    summary.to_csv(OUT_DIR / "group_summary.csv", index=False)
    print("Bảng tổng hợp theo nhóm:\n", summary)

    # Biểu đồ 1: nhu cầu trung bình theo nhóm kết hợp.
    plt.figure(figsize=(10, 5))
    sns.barplot(data=summary, x="Wind_Visibility_Group", y="mean")
    plt.xticks(rotation=35, ha="right")
    plt.ylabel("Số xe thuê trung bình theo giờ")
    plt.xlabel("Nhóm Gió × Tầm nhìn")
    plt.title("Nhu cầu thuê xe trung bình theo Gió × Tầm nhìn (giờ khô)")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "chart1_group_means.png", dpi=160)
    plt.close()

    # Biểu đồ 2: heatmap trung bình và số lượng mẫu theo tầm nhìn và gió.
    heat_mean = dry.pivot_table(index="Visibility_Group", columns="Wind_Group", values=TARGET, aggfunc="mean")
    heat_count = dry.pivot_table(index="Visibility_Group", columns="Wind_Group", values=TARGET, aggfunc="count")
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    sns.heatmap(heat_mean, annot=True, fmt=".0f", cmap="YlGnBu", ax=axes[0])
    axes[0].set_title("Lượt thuê trung bình")
    sns.heatmap(heat_count, annot=True, fmt=".0f", cmap="Blues", ax=axes[1])
    axes[1].set_title("Số quan sát theo giờ")
    fig.suptitle("Gió × Tầm nhìn (giờ khô)")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "chart2_heatmaps.png", dpi=160)
    plt.close()

    # D5: khoảng tin cậy Bootstrap 95% theo phương pháp phân vị cho trung bình nhóm.
    rows = []
    for group, values in dry.groupby("Wind_Visibility_Group")[TARGET]:
        mean, lo, hi = bootstrap_mean_ci(values)
        rows.append({"group": group, "count": len(values), "mean": mean, "ci95_lower": lo, "ci95_upper": hi})
    ci_table = pd.DataFrame(rows)
    ci_table.to_csv(OUT_DIR / "bootstrap_ci95.csv", index=False)
    print("Khoảng tin cậy Bootstrap 95%:\n", ci_table)

    # D6: kiểm tra độ nhạy của ngưỡng tầm nhìn, giữ nguyên các nhóm gió theo phân vị.
    sens_rows = []
    for threshold in SENSITIVITY_THRESHOLDS:
        visibility_label = np.where(dry[VIS] < threshold, "Low visibility", "Higher visibility")
        tmp = dry.assign(Visibility_Group=visibility_label)
        for (wind_group, vis_group), values in tmp.groupby(["Wind_Group", "Visibility_Group"], observed=False)[TARGET]:
            sens_rows.append({"threshold_m": threshold, "wind_group": str(wind_group),
                            "visibility_group": vis_group, "count": len(values), "mean": values.mean()})
    sens = pd.DataFrame(sens_rows)
    sens.to_csv(OUT_DIR / "visibility_threshold_sensitivity.csv", index=False)
    plt.figure(figsize=(9, 5))
    sns.lineplot(data=sens, x="threshold_m", y="mean", hue="wind_group", style="visibility_group", markers=True)
    plt.xlabel("Ngưỡng tầm nhìn (m)")
    plt.ylabel("Lượt thuê trung bình theo giờ")
    plt.title("Độ nhạy theo ngưỡng tầm nhìn")
    plt.tight_layout()
    plt.savefig(OUT_DIR / "chart3_threshold_sensitivity.png", dpi=160)
    plt.close()
    print(f"Finished. Output folder: {OUT_DIR}")


if __name__ == "__main__":
    main()
