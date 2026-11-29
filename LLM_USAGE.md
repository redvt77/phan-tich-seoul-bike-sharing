# Nhật ký sử dụng công cụ AI

| Ngày | Công cụ | Nội dung đã hỏi (Prompt / Vấn đề) | Cách sử dụng & Tự chỉnh sửa |
| :--- | :--- | :--- | :--- |
| 14/11/2026 | Gemini | Hỏi công thức khí tượng chuẩn (Environment Canada) để tính chỉ số `Humidex` từ `Temperature(°C)` và `Dew point temperature(°C)` trong `pandas`. | Áp dụng công thức Humidex vào hàm tính toán; kiểm chứng các ngưỡng cảm giác nhiệt tiêu chuẩn: `<29` thoải mái, `30–39` hơi khó chịu, `≥40` rất khó chịu. |
| 14/11/2026 | Gemini | Hỏi cách chia khoảng `Humidex` kết hợp tính khoảng tin cậy 95% bằng Bootstrap để xác định vùng đạt đỉnh và ngưỡng bắt đầu giảm nhu cầu. | Tự viết hàm tính trung bình kèm khoảng tin cậy Bootstrap 95% theo ngày (`n_boot=2000`, `seed=42`) cho từng khoảng 5 đơn vị Humidex. |
| 15/11/2026 | Gemini | Hỏi cách tổng hợp dữ liệu theo cấp độ `Ngày` để tính tỷ trọng lượt thuê buổi tối (`19:00–23:00`) so với cả ngày, tách `Ngày thường` / `Cuối tuần` và kiểm soát `Holiday`. | Chuyển đổi dữ liệu từ giờ sang cấp độ ngày đủ 24 giờ; lọc `No Holiday` và ngày khô để tránh nhiễu hành vi. |
| 15/11/2026 | Gemini | Hỏi phương pháp ước lượng độ bất định và kiểm tra độ bền vững khi so sánh tỷ trọng thuê xe buổi tối giữa `Ngày nóng` và `Ngày mát`. | Áp dụng Bootstrap theo ngày cho hiệu số tỷ trọng giữa ngày nóng và ngày dịu mát, kiểm tra lại riêng trong mùa Hè và qua 4 kịch bản độ bền vững. |
| 16/11/2026 | Gemini | Điều chỉnh nội dung giới thiệu dataset trong `01_collection_exploration.ipynb` cho phù hợp với bài báo cáo. | Đối chiếu lại thông tin nguồn UCI, giấy phép CC BY 4.0 và số lượng trạm đo thực tế trong dữ liệu trước khi đưa vào notebook. |
| 17/11/2026 | Gemini | Những điều cần phân tích và làm rõ trong quá trình EDA với bộ dữ liệu. |  Tham khảo quá trình và các bước cần khám phá, xử lý dữ liệu.              |
| 18/11/2026 | Gemini | Ma trận tương quan Correlation heatmap là gì và hiện tượng đa cộng tuyến tính là gì. | Dùng để phát hiện tương quan cao (`r > 0,9`) giữa nhiệt độ và điểm sương, từ đó quyết định loại bỏ `dew_point_temperature` ở mô hình ML. |
