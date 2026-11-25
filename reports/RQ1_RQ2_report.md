# Báo cáo phân tích RQ1 và RQ2

## RQ1. Sự kết hợp giữa tốc độ gió và tầm nhìn

### Phác thảo tiền xử lý
- Đọc CSV, kiểm tra tên cột, kiểu dữ liệu, giá trị thiếu và trùng lặp.
- Chuyển các biến cần thiết sang dạng số.
- Đổi `Visibility (10m)` sang mét bằng cách nhân 10.
- Chỉ lọc các quan sát theo giờ có `Rainfall(mm) = 0` và `Snowfall (cm) = 0`.
- Chia tốc độ gió và tầm nhìn thành ba nhóm theo tam phân vị.
- Tính số quan sát, trung bình, trung vị và độ lệch chuẩn của số xe thuê cho từng tổ hợp.

### Phương pháp phân tích
Dùng thống kê mô tả kết hợp bảng chéo/heatmap và biểu đồ cột. Cách chia nhóm theo tam phân vị giúp số quan sát giữa các nhóm tương đối cân bằng. Đây là phân tích mối liên hệ, không chứng minh tác động nhân quả.

### Biểu đồ
Sau khi chạy script, xem:
- `reports/figures/RQ1_heatmap.png`
- `reports/figures/RQ1_bar.png`

### Kết luận
Không điền số liệu giả định. Số liệu thực tế được tạo từ file CSV khi chạy script và lưu trong `reports/RQ1_group_summary.csv`. Khi viết kết luận, nêu nhóm có trung bình cao nhất/thấp nhất, số quan sát của mỗi nhóm và mức chênh lệch.

## RQ2. Ngày lễ có làm thay đổi cấu trúc nhu cầu theo giờ và mùa?

### Phác thảo tiền xử lý
- Chuyển `Date` sang kiểu ngày; `Hour` sang số nguyên 0–23.
- Chuẩn hóa nhãn `Holiday` và `Seasons`.
- Loại bỏ các dòng thiếu dữ liệu ở biến cần phân tích.
- Đếm số ngày duy nhất cho từng loại ngày để đánh giá độ đại diện.
- Tính số xe thuê trung bình theo `Seasons × Holiday × Hour` và `Seasons × Holiday`.

### Phương pháp phân tích
So sánh đường nhu cầu theo 24 giờ giữa ngày lễ và ngày thường trong từng mùa. Tính chênh lệch tuyệt đối và phần trăm theo mùa:
`(Trung bình ngày lễ - Trung bình ngày thường) / Trung bình ngày thường × 100%`.

### Biểu đồ
Sau khi chạy script, xem:
- `reports/figures/RQ2_hourly.png`
- `reports/figures/RQ2_season.png`

### Kết luận
Số liệu thực tế được tạo trong `reports/RQ2_hourly_summary.csv` và `reports/RQ2_season_comparison.csv`. Khi diễn giải cần nêu số ngày lễ/ngày thường. Vì số ngày lễ thường ít hơn nhiều, không nên xem chênh lệch mô tả là bằng chứng nhân quả; nếu làm suy luận thống kê, nên bootstrap theo cụm ngày thay vì coi từng giờ là độc lập.

## Nguồn dữ liệu
UCI Machine Learning Repository, Seoul Bike Sharing Demand:
https://archive.ics.uci.edu/dataset/560/seoul+bike+sharing+demand

Giấy phép: CC BY 4.0.
