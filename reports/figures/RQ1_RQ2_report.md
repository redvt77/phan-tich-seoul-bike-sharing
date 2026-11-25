# BÁO CÁO PHÂN TÍCH RQ1 VÀ RQ2 – SEOUL BIKE SHARING DEMAND

**Biến kết quả:** `Rented Bike Count` – số xe thuê trong một giờ.  
**Nguồn:** UCI Seoul Bike Sharing Demand, giấy phép CC BY 4.0.

> Số liệu kết luận dưới đây là số liệu được cung cấp từ lần chạy phân tích CSV trước đó. Khi chạy lại mã trên phiên bản dữ liệu/tiền xử lý khác, cần đối chiếu bảng kết quả được sinh ra.

# Câu 1. Sự kết hợp giữa tốc độ gió và tầm nhìn ảnh hưởng như thế nào đến nhu cầu thuê xe đạp?

## 1. Phác thảo tiền xử lý bằng chữ
1. Đọc CSV; kiểm tra số dòng/cột, kiểu dữ liệu, thiếu dữ liệu và dòng trùng.
2. Chuyển số xe thuê, tốc độ gió, tầm nhìn, lượng mưa và tuyết sang kiểu số.
3. Đổi `Visibility (10m)` sang mét: `Visibility_m = Visibility (10m) * 10`.
4. Loại dòng thiếu các biến cần phân tích.
5. Chỉ giữ quan sát theo giờ có mưa bằng 0 và tuyết bằng 0. Đây là lọc theo giờ, không loại nguyên ngày.
6. Chia tốc độ gió và tầm nhìn thành ba nhóm theo tam phân vị: thấp, trung bình, cao.
7. Ghép hai nhóm thành 9 tổ hợp; tính số quan sát, trung bình, trung vị và độ lệch chuẩn.

## 2. Code tiền xử lý
```python
import pandas as pd
df = pd.read_csv("data/raw/SeoulBikeData.csv",
                 sep=None, engine="python", encoding="unicode_escape")
cols = ["Rented Bike Count", "Wind speed (m/s)", "Visibility (10m)",
        "Rainfall(mm)", "Snowfall (cm)"]
for c in cols:
    df[c] = pd.to_numeric(df[c], errors="coerce")
df = df.dropna(subset=cols).copy()
df["Visibility_m"] = df["Visibility (10m)"] * 10
rq1 = df[(df["Rainfall(mm)"] == 0) &
         (df["Snowfall (cm)"] == 0)].copy()
rq1["Wind_group"] = pd.qcut(
    rq1["Wind speed (m/s)"], 3,
    labels=["Thấp", "Trung bình", "Cao"], duplicates="drop")
rq1["Visibility_group"] = pd.qcut(
    rq1["Visibility_m"], 3,
    labels=["Thấp", "Trung bình", "Cao"], duplicates="drop")
```

## 3. Giải thích phương pháp phân tích
Dùng thống kê mô tả hai chiều. Trung bình cho biết mức thuê bình quân mỗi giờ; trung vị hạn chế ảnh hưởng của các giờ bất thường; số quan sát cho biết mức độ dữ liệu hỗ trợ từng nhóm. Heatmap thể hiện tương quan mô tả giữa hai yếu tố thời tiết và mức thuê. Biểu đồ cột giúp so sánh trực tiếp 9 tổ hợp. Tam phân vị là ngưỡng tương đối theo phân phối dữ liệu, không phải ngưỡng an toàn thời tiết. Phân tích chưa kiểm soát giờ, mùa, thứ trong tuần và các yếu tố khác, nên không chứng minh quan hệ nhân quả.

## 4. Code phân tích và biểu đồ (2 biểu đồ)
```python
import matplotlib.pyplot as plt
import seaborn as sns

summary = (rq1.groupby(["Wind_group", "Visibility_group"], observed=False)
           ["Rented Bike Count"]
           .agg(n="count", mean="mean", median="median", std="std")
           .reset_index())
print(summary.to_string(index=False))

# Biểu đồ 1: heatmap
p = summary.pivot(index="Visibility_group",
                  columns="Wind_group", values="mean")
plt.figure(figsize=(8, 5))
sns.heatmap(p, annot=True, fmt=".1f", cmap="YlGnBu",
            cbar_kws={"label": "Số xe thuê trung bình (xe/giờ)"})
plt.title("RQ1 – Nhu cầu thuê theo tổ hợp tốc độ gió và tầm nhìn")
plt.xlabel("Nhóm tốc độ gió")
plt.ylabel("Nhóm tầm nhìn")
plt.tight_layout()
plt.show()

# Biểu đồ 2: cột 9 tổ hợp
summary["Tổ hợp"] = (summary["Wind_group"].astype(str) + " – " +
                     summary["Visibility_group"].astype(str))
plt.figure(figsize=(11, 5))
ax = sns.barplot(data=summary, x="Tổ hợp", y="mean")
ax.set_title("RQ1 – Số xe thuê trung bình theo 9 tổ hợp")
ax.set_xlabel("Tổ hợp tốc độ gió – tầm nhìn")
ax.set_ylabel("Số xe thuê trung bình (xe/giờ)")
plt.xticks(rotation=35, ha="right")
for c in ax.containers:
    ax.bar_label(c, fmt="%.1f", padding=2, fontsize=8)
plt.tight_layout()
plt.show()
```

## 5. Kết luận có số liệu cụ thể
Sau khi lọc các giờ không mưa và không tuyết còn **7.534 quan sát**.

| Tốc độ gió | Tầm nhìn | Số quan sát | Thuê trung bình (xe/giờ) |
|---|---|---:|---:|
| Thấp | Thấp | 1.046 | 541,2 |
| Thấp | Trung bình | 779 | 625,4 |
| Thấp | Cao | 716 | 730,8 |
| Trung bình | Thấp | 831 | 717,1 |
| Trung bình | Trung bình | 763 | 837,0 |
| Trung bình | Cao | 949 | **993,5** |
| Cao | Thấp | 635 | 902,1 |
| Cao | Trung bình | 977 | 967,4 |
| Cao | Cao | 838 | 876,7 |

Tổ hợp **gió trung bình – tầm nhìn cao** có trung bình cao nhất, **993,5 xe/giờ** (949 quan sát). Tổ hợp **gió thấp – tầm nhìn thấp** thấp nhất, **541,2 xe/giờ** (1.046 quan sát). Chênh lệch là **452,3 xe/giờ**. Ở nhóm tầm nhìn cao, trung bình tăng từ 730,8 (gió thấp) lên 993,5 (gió trung bình), rồi giảm còn 876,7 (gió cao). Như vậy, không có quy luật tuyến tính đơn giản rằng gió càng mạnh thì nhu cầu luôn giảm.

**Trả lời câu hỏi:** Tổ hợp tốc độ gió và tầm nhìn có liên hệ với mức thuê khác nhau. Nhu cầu cao nhất xuất hiện ở nhóm gió trung bình, tầm nhìn cao; thấp nhất ở nhóm gió thấp, tầm nhìn thấp. Đây là kết quả mô tả, không chứng minh gió/tầm nhìn trực tiếp gây ra thay đổi nhu cầu. Ngưỡng tầm nhìn tuyệt đối 1.000 m chỉ có 17 quan sát nên không dùng làm nhóm chính.

---

# Câu 2. Ngày lễ có làm thay đổi cấu trúc nhu cầu thuê xe theo giờ và theo mùa so với ngày bình thường không?

## 1. Phác thảo tiền xử lý bằng chữ
1. Chuyển `Date` thành ngày tháng, `Hour` thành số nguyên 0–23.
2. Chuẩn hóa nhãn `Holiday` và `Seasons`.
3. Loại các dòng thiếu dữ liệu ở ngày, giờ, mùa, loại ngày và số xe thuê.
4. Đếm số ngày duy nhất ở nhóm ngày lễ/ngày thường và theo mùa.
5. Tính trung bình số xe thuê theo `Seasons × Holiday × Hour`.
6. Tính trung bình theo mùa và loại ngày; tính chênh lệch tuyệt đối và phần trăm.

## 2. Code tiền xử lý
```python
rq2 = df.copy()
rq2["Date"] = pd.to_datetime(rq2["Date"], dayfirst=True, errors="coerce")
rq2["Hour"] = pd.to_numeric(rq2["Hour"], errors="coerce")
rq2["Seasons"] = rq2["Seasons"].astype(str).str.strip()
rq2["Holiday"] = rq2["Holiday"].astype(str).str.strip()
rq2 = rq2.dropna(subset=[
    "Date", "Hour", "Seasons", "Holiday", "Rented Bike Count"
]).copy()
rq2["Hour"] = rq2["Hour"].astype(int)
rq2 = rq2[rq2["Hour"].between(0, 23)]
rq2 = rq2[rq2["Holiday"].isin(["Holiday", "No Holiday"])]
```

## 3. Giải thích phương pháp phân tích
Phân tích hai mức. Thứ nhất, tính trung bình theo từng giờ trong ngày, tách ngày lễ/ngày thường và từng mùa; đường biểu diễn cho thấy khung giờ cao điểm/thấp điểm và hình dạng nhu cầu. Thứ hai, so sánh trung bình ngày lễ với ngày thường trong từng mùa. Phần trăm thay đổi:
`(TB ngày lễ - TB ngày thường) / TB ngày thường * 100%`.
Giá trị âm nghĩa là ngày lễ thấp hơn; dương nghĩa là cao hơn. Đếm ngày duy nhất để tránh nhầm số giờ với số ngày độc lập. Các giờ trong cùng ngày có thể tương quan; nếu kiểm định suy luận nên bootstrap theo cụm ngày.

## 4. Code phân tích và biểu đồ (2 biểu đồ)
```python
import matplotlib.pyplot as plt
import seaborn as sns

day_counts = rq2.groupby("Holiday")["Date"].nunique()
hourly = (rq2.groupby(["Seasons", "Holiday", "Hour"], observed=False)
          ["Rented Bike Count"].mean().reset_index())
season_mean = (rq2.groupby(["Seasons", "Holiday"], observed=False)
               ["Rented Bike Count"].mean().reset_index())
wide = season_mean.pivot(index="Seasons", columns="Holiday",
                         values="Rented Bike Count")
wide["Chenh_lech"] = wide["Holiday"] - wide["No Holiday"]
wide["Thay_doi_%"] = wide["Chenh_lech"] / wide["No Holiday"] * 100
print(day_counts)
print(wide.round(2))

# Biểu đồ 1: đường theo giờ, chia theo mùa
fig, axes = plt.subplots(2, 2, figsize=(13, 8), sharex=True)
for ax, s in zip(axes.flat, ["Spring", "Summer", "Autumn", "Winter"]):
    part = hourly[hourly["Seasons"] == s]
    if not part.empty:
        sns.lineplot(data=part, x="Hour", y="Rented Bike Count",
                     hue="Holiday", marker="o", ax=ax)
        ax.set_title(f"Mùa {s}")
        ax.set_xlabel("Giờ trong ngày")
        ax.set_ylabel("Số xe thuê trung bình (xe/giờ)")
        ax.set_xticks(range(0, 24, 2))
        ax.grid(alpha=.25)
fig.suptitle("RQ2 – Nhu cầu theo giờ: ngày lễ và ngày thường", y=1.02)
plt.tight_layout()
plt.show()

# Biểu đồ 2: cột theo mùa
plt.figure(figsize=(9, 5))
ax = sns.barplot(data=season_mean, x="Seasons",
                 y="Rented Bike Count", hue="Holiday")
ax.set_title("RQ2 – So sánh nhu cầu trung bình theo mùa")
ax.set_xlabel("Mùa")
ax.set_ylabel("Số xe thuê trung bình (xe/giờ)")
ax.legend(title="Loại ngày")
plt.tight_layout()
plt.show()
```

## 5. Kết luận có số liệu cụ thể
Dữ liệu có **17 ngày lễ** và **336 ngày thường**. Trung bình toàn bộ các giờ thuộc ngày lễ là **529,2 xe/giờ**, thấp hơn mức **739,3 xe/giờ** của ngày thường.

| Mùa | Ngày thường (xe/giờ) | Ngày lễ (xe/giờ) | Thay đổi |
|---|---:|---:|---:|
| Xuân | 750,1 | 635,3 | -15,3% |
| Hè | 1.034,3 | 1.022,1 | -1,2% |
| Thu | 922,9 | 948,1 | +2,7% |
| Đông | 232,3 | 156,6 | -32,6% |

Mùa Đông giảm mạnh nhất (**-32,6%**), tiếp theo là Xuân (**-15,3%**) và Hè (**-1,2%**). Mùa Thu là ngoại lệ: ngày lễ cao hơn ngày thường **2,7%**.

**Trả lời câu hỏi:** Có dấu hiệu ngày lễ đi kèm thay đổi cấu trúc nhu cầu theo giờ và theo mùa, nhưng không đồng nhất. Nhu cầu trung bình ngày lễ thấp hơn ở Xuân, Hè, Đông nhưng nhỉnh hơn ở Thu. Không thể kết luận ngày lễ luôn làm nhu cầu giảm. Số ngày lễ chỉ 17 ngày, ít hơn nhiều so với 336 ngày thường; kết quả có thể nhạy với một vài ngày đặc biệt. Cần dữ liệu nhiều năm và phương pháp suy luận có xét cụm ngày trước khi khái quát.

---

# Kết luận chung và đối tượng hưởng lợi

- **Đơn vị vận hành xe đạp công cộng:** tham khảo xu hướng để lập kế hoạch phân bổ xe.
- **Bộ phận điều phối/bảo trì:** chuẩn bị nhân lực và lịch bảo trì theo khung giờ, mùa.
- **Cơ quan quản lý giao thông:** hiểu thêm mối liên hệ giữa thời tiết, ngày lễ và nhu cầu di chuyển bằng xe đạp.

Hai câu hỏi mới cung cấp bằng chứng mô tả. Để hỗ trợ quyết định vận hành, nên phân tích thêm nhiệt độ, độ ẩm, ngày trong tuần, giờ, mùa và xu hướng theo năm; không sử dụng kết quả này như bằng chứng nhân quả.

## Nguồn
UCI Machine Learning Repository – Seoul Bike Sharing Demand:  
https://archive.ics.uci.edu/dataset/560/seoul+bike+sharing+demand  
Giấy phép CC BY 4.0.
