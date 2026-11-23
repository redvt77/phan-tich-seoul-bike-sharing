# RQ1 – Tốc độ gió × Tầm nhìn và nhu cầu thuê xe đạp Seoul (TV1)

## Câu hỏi nghiên cứu
Sự kết hợp giữa tốc độ gió và tầm nhìn liên quan như thế nào đến nhu cầu thuê xe đạp theo giờ?

## Bộ dữ liệu
- Bộ dữ liệu: Seoul Bike Sharing Demand (Kho dữ liệu UCI Machine Learning Repository)
- Nguồn: https://archive.ics.uci.edu/dataset/560/seoul+bike+sharing+demand
- Giấy phép: CC BY 4.0 (theo thông tin UCI)
- Đơn vị quan sát: một giờ
- Biến mục tiêu: `Rented Bike Count` (số xe đạp được thuê)

## Kế hoạch phân tích
1. Kiểm tra các cột cần thiết, kiểu dữ liệu, giá trị thiếu và thống kê cơ bản.
2. Lọc các quan sát theo giờ không có mưa và không có tuyết (`Rainfall(mm) == 0` và `Snowfall (cm) == 0`). Đây là lọc theo giờ, không phải lọc nguyên ngày.
3. Chia tốc độ gió thành ba nhóm theo phân vị (Thấp, Trung bình, Cao). Phân loại tầm nhìn theo ngưỡng cơ sở 1.000 m (Tầm nhìn thấp / Tầm nhìn cao hơn). Ngưỡng 1.000 m là lựa chọn phân tích, không phải định nghĩa khí tượng chính thức.
4. So sánh số lượt thuê trung bình và trung vị giữa các nhóm kết hợp; kiểm tra số lượng quan sát để tránh diễn giải quá mức những nhóm có ít dữ liệu.
5. Ước lượng khoảng tin cậy 95% cho trung bình mỗi nhóm bằng Bootstrap (phương pháp phân vị).
6. Kiểm tra độ nhạy với các ngưỡng tầm nhìn 500, 1.000, 1.500 và 2.000 m.

## Biểu đồ
- Số lượt thuê trung bình theo nhóm Gió × Tầm nhìn.
- Heatmap thể hiện trung bình theo nhóm và số lượng quan sát tương ứng.
- Biểu đồ kiểm tra độ nhạy với các ngưỡng tầm nhìn khác nhau.

## Kết quả
> Chỉ điền phần này sau khi chạy notebook/script trên bộ dữ liệu thực tế. Không tự tạo số liệu.

## Diễn giải và hạn chế
- Đây là phân tích khám phá mối liên hệ, không chứng minh gió hoặc tầm nhìn gây ra thay đổi trong nhu cầu thuê.
- Tập dữ liệu lọc khô loại bỏ các giờ mưa/tuyết; kết quả có thể không đại diện cho điều kiện thời tiết ẩm ướt.
- Các nhóm tốc độ gió theo phân vị là tương đối trong bộ dữ liệu này.
- Ngưỡng tầm nhìn là lựa chọn phân tích; kiểm tra độ nhạy giúp đánh giá liệu kết luận có thay đổi khi đổi ngưỡng.
- Cần xem xét kích thước nhóm và khoảng Bootstrap trước khi đưa ra nhận định.

## Khả năng tái lập
Notebook: `notebooks/analysis-tv1.ipynb`  
Script: `scripts/rq1_wind_visibility_analysis.py`
