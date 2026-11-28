# Nhật ký sử dụng công cụ AI 

| Ngày | Thành viên | Công cụ | Nội dung đã hỏi (Prompt / Vấn đề) | Cách sử dụng & Tự chỉnh sửa |
| :--- | :--- | :--- | :--- | :--- |
| 16/11/2026 | TV3 | Gemini | Điều chỉnh nội dung giới thiệu dataset trong 01_collection_exploration.ipynb cho phù hợp với bài báo cáo |  |
|      18/11/2026|      TV3|      Gemini|      Ma trận tương quan Correlation heatmap là gì         |      |
|      17/11/2026|      TV3|      Gemini|      Những điều cần phân tích và làm rõ trong quá trình EDA với bộ dữ liệu                        |      |
| 18/11/2026     | TV3     | Gemini     | Hiện tượng đa cộng tuyến tính là gì            |      | |  |
| 14/11/2026 | TV2 | Gemini | Hỏi công thức khí tượng chuẩn (Environment Canada) để tính chỉ số `Humidex` từ `Temperature(°C)` và `Dew point temperature(°C)` trong `pandas`. | Áp dụng công thức Humidex vào hàm `add_humidex()` trong `src/`; kiểm chứng các ngưỡng cảm giác nhiệt tiêu chuẩn: `<29` thoải mái, `30–39` hơi khó chịu, `≥40` rất khó chịu. |
| 14/11/2026 | TV2 | Gemini | Hỏi cách chia khoảng `Humidex` kết hợp tính khoảng tin cậy 95% bằng Bootstrap và vẽ đường làm mượt (LOWESS / hồi quy đa thức) để xác định vùng đạt đỉnh và ngưỡng bắt đầu giảm nhu cầu. | Tự viết hàm tính trung bình và trung vị kèm khoảng tin cậy Bootstrap 95% (`B=1000`, `random_state=42`) cho từng khoảng `2` đơn vị Humidex; vẽ biểu đồ phân tán mật độ để hạn chế ngoại suy ở hai đầu mút có ít mẫu. |
| 15/11/2026 | TV2 | Gemini | Hỏi cách tổng hợp dữ liệu theo cấp độ `Ngày` để tính tỷ trọng lượt thuê buổi tối (`18:00–23:00`) so với ban ngày (`08:00–17:00`), đồng thời tách riêng `Ngày thường` và `Cuối tuần` và kiểm soát ngày lễ (`Holiday`). | Chuyển đổi dữ liệu từ cấp độ giờ sang cấp độ ngày để mỗi ngày là một quan sát độc lập; tính `Evening Share = lượt thuê buổi tối / (lượt thuê ban ngày + lượt thuê buổi tối)`. Lọc `No Holiday` làm tập chính và kiểm tra riêng nhóm `Holiday` để tránh nhiễu hành vi. |
| 15/11/2026 | TV2 | Gemini | Hỏi nên dùng kiểm định thống kê và thước đo độ lớn ảnh hưởng nào để chứng minh sự chênh lệch tỷ trọng thuê xe buổi tối giữa `Ngày nóng` và `Ngày mát` trong từng nhóm `Ngày thường` và `Cuối tuần`. | Sử dụng kiểm định phi tham số `scipy.stats.mannwhitneyu`, kết hợp tính hiệu số trung vị với khoảng tin cậy Bootstrap 95% và chỉ số Cliff's delta để lượng hóa mức độ khác biệt thực tế. |
