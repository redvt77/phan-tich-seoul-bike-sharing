from pathlib import Path
import argparse
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

REQUIRED = [
    "Date", "Rented Bike Count", "Hour", "Temperature(°C)",
    "Humidity(%)", "Wind speed (m/s)", "Visibility (10m)",
    "Rainfall(mm)", "Snowfall (cm)", "Seasons", "Holiday"
]

def load_data(path):
    # SeoulBikeData.csv thường dùng dấu chấm phẩy; thử tự nhận diện delimiter.
    df = pd.read_csv(path, sep=None, engine="python", encoding="unicode_escape")
    df.columns = [str(c).strip() for c in df.columns]
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Thiếu cột bắt buộc: {missing}. Các cột hiện có: {list(df.columns)}")
    return df

def prepare_data(df):
    d = df.copy()
    d["Date"] = pd.to_datetime(d["Date"], dayfirst=True, errors="coerce")
    numeric = ["Rented Bike Count", "Hour", "Wind speed (m/s)",
               "Visibility (10m)", "Rainfall(mm)", "Snowfall (cm)"]
    for col in numeric:
        d[col] = pd.to_numeric(d[col], errors="coerce")
    d["Seasons"] = d["Seasons"].astype(str).str.strip()
    d["Holiday"] = d["Holiday"].astype(str).str.strip()
    d = d.dropna(subset=["Date", "Rented Bike Count", "Hour", "Wind speed (m/s)",
                         "Visibility (10m)", "Rainfall(mm)", "Snowfall (cm)",
                         "Seasons", "Holiday"])
    d["Hour"] = d["Hour"].astype(int)
    d["Visibility_m"] = d["Visibility (10m)"] * 10
    return d

def rq1_analysis(df, outdir):
    # Chỉ giữ các giờ không mưa/không tuyết; đây không phải lọc nguyên ngày.
    d = df[(df["Rainfall(mm)"] == 0) & (df["Snowfall (cm)"] == 0)].copy()
    d["Wind_group"] = pd.qcut(d["Wind speed (m/s)"], q=3,
                              labels=["Thấp", "Trung bình", "Cao"], duplicates="drop")
    d["Visibility_group"] = pd.qcut(d["Visibility_m"], q=3,
                                    labels=["Thấp", "Trung bình", "Cao"], duplicates="drop")
    # Nếu dữ liệu có quá nhiều giá trị trùng khiến qcut không tạo đủ 3 nhóm,
    # dùng rank(method='first') để chia thành ba nhóm có kích thước gần bằng nhau.
    if d["Wind_group"].isna().any() or d["Visibility_group"].isna().any():
        d["Wind_group"] = pd.qcut(d["Wind speed (m/s)"].rank(method="first"), 3,
                                  labels=["Thấp", "Trung bình", "Cao"])
        d["Visibility_group"] = pd.qcut(d["Visibility_m"].rank(method="first"), 3,
                                        labels=["Thấp", "Trung bình", "Cao"])
    summary = (d.groupby(["Wind_group", "Visibility_group"], observed=False)
               ["Rented Bike Count"].agg(n="count", mean="mean", median="median", std="std")
               .reset_index())
    summary.to_csv(outdir/"RQ1_group_summary.csv", index=False, encoding="utf-8-sig")

    pivot = summary.pivot(index="Visibility_group", columns="Wind_group", values="mean")
    plt.figure(figsize=(8, 5))
    sns.heatmap(pivot, annot=True, fmt=".1f", cmap="YlGnBu",
                cbar_kws={"label": "Số xe thuê trung bình (xe/giờ)"})
    plt.title("RQ1. Nhu cầu thuê xe theo tổ hợp tốc độ gió và tầm nhìn")
    plt.xlabel("Nhóm tốc độ gió")
    plt.ylabel("Nhóm tầm nhìn")
    plt.tight_layout()
    plt.savefig(outdir/"figures"/"RQ1_heatmap.png", dpi=180)
    plt.close()

    summary["Combination"] = summary["Wind_group"].astype(str) + " – " + summary["Visibility_group"].astype(str)
    plt.figure(figsize=(11, 5))
    ax = sns.barplot(data=summary, x="Combination", y="mean", color="#4C78A8")
    ax.set_title("RQ1. Số xe thuê trung bình theo 9 tổ hợp gió – tầm nhìn")
    ax.set_xlabel("Tổ hợp (gió – tầm nhìn)")
    ax.set_ylabel("Số xe thuê trung bình (xe/giờ)")
    plt.xticks(rotation=35, ha="right")
    for container in ax.containers:
        ax.bar_label(container, fmt="%.1f", padding=2, fontsize=8)
    plt.tight_layout()
    plt.savefig(outdir/"figures"/"RQ1_bar.png", dpi=180)
    plt.close()

    print("\n=== RQ1: TÓM TẮT ===")
    print(f"Số quan sát sau lọc không mưa/không tuyết: {len(d):,}")
    print(summary.sort_values("mean", ascending=False).to_string(index=False))
    return summary

def rq2_analysis(df, outdir):
    d = df[df["Holiday"].isin(["Holiday", "No Holiday"])].copy()
    # Trung bình theo giờ và mùa; mỗi hàng là một quan sát theo giờ.
    hourly = (d.groupby(["Seasons", "Holiday", "Hour"], observed=False)
              ["Rented Bike Count"].mean().reset_index())
    hourly.to_csv(outdir/"RQ2_hourly_summary.csv", index=False, encoding="utf-8-sig")

    season = (d.groupby(["Seasons", "Holiday"], observed=False)
              ["Rented Bike Count"].mean().reset_index())
    wide = season.pivot(index="Seasons", columns="Holiday", values="Rented Bike Count")
    if "Holiday" in wide and "No Holiday" in wide:
        wide["Difference"] = wide["Holiday"] - wide["No Holiday"]
        wide["Percent_change"] = wide["Difference"] / wide["No Holiday"] * 100
    wide.to_csv(outdir/"RQ2_season_comparison.csv", encoding="utf-8-sig")

    fig, axes = plt.subplots(2, 2, figsize=(13, 8), sharex=True, sharey=False)
    seasons = [s for s in ["Spring", "Summer", "Autumn", "Winter"] if s in d["Seasons"].unique()]
    for ax, s in zip(axes.flat, seasons):
        sub = hourly[hourly["Seasons"] == s]
        sns.lineplot(data=sub, x="Hour", y="Rented Bike Count", hue="Holiday",
                     marker="o", ax=ax)
        ax.set_title(f"Mùa {s}")
        ax.set_xlabel("Giờ trong ngày")
        ax.set_ylabel("Số xe thuê trung bình (xe/giờ)")
        ax.set_xticks(range(0, 24, 2))
        ax.grid(alpha=.25)
    for ax in axes.flat[len(seasons):]:
        ax.set_visible(False)
    fig.suptitle("RQ2. Nhu cầu thuê xe theo giờ: ngày lễ và ngày thường", y=1.02)
    fig.tight_layout()
    fig.savefig(outdir/"figures"/"RQ2_hourly.png", dpi=180, bbox_inches="tight")
    plt.close(fig)

    plt.figure(figsize=(9, 5))
    ax = sns.barplot(data=season, x="Seasons", y="Rented Bike Count", hue="Holiday")
    ax.set_title("RQ2. So sánh nhu cầu thuê xe trung bình theo mùa")
    ax.set_xlabel("Mùa")
    ax.set_ylabel("Số xe thuê trung bình (xe/giờ)")
    ax.legend(title="Loại ngày")
    plt.tight_layout()
    plt.savefig(outdir/"figures"/"RQ2_season.png", dpi=180)
    plt.close()

    day_counts = d.groupby("Holiday")["Date"].nunique()
    print("\n=== RQ2: TÓM TẮT ===")
    print("Số ngày theo loại ngày:")
    print(day_counts.to_string())
    print("\nTrung bình theo mùa:")
    print(wide.round(2).to_string())
    return hourly, wide, day_counts

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="data/raw/SeoulBikeData.csv")
    parser.add_argument("--output", default="reports")
    args = parser.parse_args()
    outdir = Path(args.output)
    (outdir/"figures").mkdir(parents=True, exist_ok=True)
    df = prepare_data(load_data(args.input))
    print(f"Dữ liệu hợp lệ: {len(df):,} dòng; {df.shape[1]} cột.")
    rq1_analysis(df, outdir)
    rq2_analysis(df, outdir)
    print(f"\nĐã lưu kết quả tại: {outdir.resolve()}")

if __name__ == "__main__":
    main()
