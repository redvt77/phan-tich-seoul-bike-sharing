# Phân Tích & Dự Báo Nhu Cầu Thuê Xe Đạp Công Cộng Seoul (Ddareungi)

Dự án môn học **CSC17104 — Lập trình cho Khoa học Dữ liệu**, Khoa Công nghệ Thông tin, Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM.

---

## 1. Thành viên nhóm & Phân công công việc

| STT | Họ và tên | MSSV | Vai trò chính trong nhóm | Nhiệm vụ đảm nhiệm |
|:---:|:---|:---:|:---|:---|
| 1 | **Lê Đức Thành** (TV1) |    24120447| Dữ liệu, EDA & Phân tích thống kê | Phụ trách câu hỏi Non-ML **Q1** (tác động kết hợp của gió và tầm nhìn) và **Q2** (cấu trúc nhu cầu ngày lễ theo giờ và theo mùa); viết script tiền xử lý. |
| 2 | **Lý Phương Toàn** (TV2) |  24120231| Phân tích thống kê    | Phụ trách câu hỏi Non-ML **Q3** (ngưỡng nóng ẩm Humidex) và **Q4** (dịch chuyển nhu cầu sang buổi tối khi trời nóng); kiểm tra độ bền vững và khoảng tin cậy. |
| 3 | **Phạm Đắc Anh** (TV3) |  24120259| Mô hình hóa ML & Tổng hợp đồ án | Phụ trách câu hỏi Non-ML **Q5** (hiệu ứng trễ sau mưa) và bài toán Machine Learning **Q6** (dự đoán nhu cầu giờ tiếp theo); ghép nối dữ liệu không khí và tổng hợp báo cáo. |

---

## 2. Giới thiệu đề tài & Bộ dữ liệu

### 2.1. Bối cảnh đề tài
Hệ thống xe đạp công cộng Ddareungi tại thủ đô Seoul (Hàn Quốc) phục vụ nhu cầu di chuyển xanh hằng ngày của người dân. Tuy nhiên, lượng thuê xe biến động khá mạnh theo khung giờ, điều kiện thời tiết và các dịp lễ, gây áp lực cho công tác điều phối nguồn cung và bảo trì. Đề tài tìm hiểu các yếu tố thời tiết, chất lượng không khí ảnh hưởng thế nào đến nhu cầu thuê xe và thử nghiệm mô hình dự đoán ngắn hạn trước 1 giờ cho bộ phận vận hành.

### 2.2. Nguồn dữ liệu & Giấy phép sử dụng
1. **Dữ liệu chính — Seoul Bike Sharing Demand:**
   - *Nguồn:* UCI Machine Learning Repository (DOI: [10.24432/C5F62R](https://doi.org/10.24432/C5F62R)).
   - *Quy mô:* 8.760 dòng $\times$ 14 cột (dữ liệu theo từng giờ từ ngày 01/12/2017 đến 30/11/2018).
   - *Giấy phép:* Creative Commons Attribution 4.0 International (CC BY 4.0), cho phép sử dụng cho mục đích học tập và nghiên cứu.
2. **Dữ liệu bổ sung — Chất lượng không khí Seoul:**
   - *Nguồn:* Cổng dữ liệu mở Seoul Open Data Plaza ([Seoul Air Quality Data](https://data.seoul.go.kr/dataList/OA-2218/S/1/datasetView.do)).
   - *Nội dung:* Nồng độ bụi mịn PM2.5, PM10 và các chất khí ô nhiễm đo tại 39–46 trạm quan trắc ở Seoul giai đoạn 2017–2018.
   - *Xử lý ghép nối:* Tổng hợp trung bình ngày toàn thành phố và ghép với bảng xe đạp theo ngày để bổ sung yếu tố môi trường.

### 2.3. Khai báo các công trình liên quan & Điểm khác biệt
Nhiều notebook công khai trên Kaggle (như các bài phân tích *Seoul Bike Sharing Demand Prediction*) thường tập trung so sánh nhiều mô hình hồi quy với phương pháp chia tập ngẫu nhiên (*random train-test split*). Điểm khác biệt của đề tài nhóm gồm:
- **Chống rò rỉ dữ liệu chuỗi thời gian:** Áp dụng chia tập theo mốc thời gian (*Time-based split*), sử dụng bụi mịn ngày hôm trước thay vì trung bình ngày hiện tại và đóng gói tiền xử lý trong `scikit-learn Pipeline`.
- **Đi sâu các câu hỏi vận hành thực tế:** Phân tích các hiện tượng phi tuyến và kiểm soát yếu tố gây nhiễu (chỉ số nóng-ẩm Humidex, dịch chuyển khung giờ tối ngày nóng, hiệu ứng trễ sau mưa, đối chiếu bụi mịn ở nhóm tầm nhìn kém).
- **Tích hợp nguồn dữ liệu mở ngoài UCI:** Kết hợp thêm bảng quan trắc chất lượng không khí của chính quyền Seoul.

---

## 3. Danh sách câu hỏi nghiên cứu

Nhóm xây dựng 6 câu hỏi nghiên cứu (5 câu hỏi phân tích thống kê Non-ML và 1 bài toán Machine Learning):

1. **Q1 (Non-ML — Lê Đức Thành):** *Sự kết hợp giữa tốc độ gió và tầm nhìn ảnh hưởng như thế nào đến nhu cầu thuê xe đạp?*
2. **Q2 (Non-ML — Lê Đức Thành):** *Ngày lễ có làm thay đổi cấu trúc nhu cầu thuê xe theo giờ và theo mùa so với ngày bình thường không?*
3. **Q3 (Non-ML — Lý Phương Toàn):** *Nhu cầu thuê xe đạt đỉnh ở mức Humidex (chỉ số cảm giác nóng-ẩm) nào, và từ mức nào thì nóng-ẩm làm nhu cầu giảm?*
4. **Q4 (Non-ML — Lý Phương Toàn):** *Khi trời nóng, nhu cầu thuê xe có dịch chuyển từ ban ngày sang buổi tối không, và khác nhau thế nào giữa ngày thường và cuối tuần?*
5. **Q5 (Non-ML — Phạm Đắc Anh):** *Có tồn tại hiệu ứng trễ sau các cơn mưa hay không: Nhu cầu thuê xe phục hồi ngay lập tức hay cần bao nhiêu giờ sau khi tạnh mưa?*
6. **Q6 (Machine Learning — Phạm Đắc Anh):** *Xây dựng mô hình Machine Learning dự đoán số lượng xe thuê (`rented_bike_count`) toàn thành phố trong khung giờ tiếp theo ($t+1$) phục vụ điều phối tổng nguồn cung xe và nhân sự vận hành.*

---

## 4. Tóm tắt một số phát hiện chính (Key Findings)

- **Gió thấp kèm tầm nhìn kém & bụi mịn tích tụ (Q1):** Tổ hợp `gió trung bình – tầm nhìn cao` đạt lượng thuê cao nhất (**993,5 xe/giờ**, `PM2.5 = 11,1 µg/m³`), trong khi `gió thấp – tầm nhìn thấp` thấp nhất (**541,2 xe/giờ**, `PM2.5 = 39,3 µg/m³`). Không có quy luật tuyến tính đơn giản rằng gió càng mạnh thì nhu cầu luôn giảm.
- **Biến đổi cấu trúc ngày lễ theo mùa (Q2):** Trung bình ngày lễ (**529,2 xe/giờ**) thấp hơn ngày thường (**739,3 xe/giờ**), giảm rõ ở mùa Đông (**−32,6%**) và Xuân (**−15,3%**), nhưng riêng mùa Thu lại nhỉnh hơn (**+2,7%**); đường cong ngày lễ thoải hơn và thiên về giải trí ban ngày.
- **Vùng "bình nguyên" Humidex 20–30 (Q3):** Nhu cầu chuẩn hóa đạt vùng đỉnh ở Humidex **20–30** (cao nhất `1,58` ở khoảng `25–30`) và giảm **21,2%** khi Humidex **≥ 35** (riêng mùa hè giảm **25,7%**).
- **Dịch chuyển sang buổi tối khi trời nóng (Q4):** Tỷ trọng buổi tối (`19–23h`) tăng từ ~23% lên **34,5%** (ngày thường) và **35,3%** (cuối tuần) vào ngày `> 30 °C`. Ngày thường giữ nguyên đỉnh tan làm `18h` và mở rộng đuôi tối, còn cuối tuần dời đỉnh từ `15h` sang `20h`.
- **Hiệu ứng trễ sau khi tạnh mưa (Q5 — Phát hiện đáng chú ý):** Nhu cầu không phục hồi ngay mà mới đạt **45,8%** sau `1h` và **54,7%** sau `2h`, cần **3–6 giờ** để phục hồi phần lớn (**75,4% – 91,3%**) và **7–11 giờ** để tiệm cận nền khô (**95,3%**); mưa vừa/to (`≥ 2 mm`) kìm hãm lâu hơn mưa nhỏ.
- **Dự báo ngắn hạn trước 1 giờ (Q6):** Mô hình Random Forest đạt **MAE = 99,86 xe/giờ** ($R^2 = 0,926$) trên tập kiểm tra độc lập, giảm **56,2%** sai số so với quy tắc lấy giờ liền trước (`227,77` xe).

---

## 5. Cấu trúc thư mục dự án

```text
phan-tich-seoul-bike-sharing/
├── README.md                           # Tổng quan dự án, phân công và hướng dẫn chạy
├── environment.yml                     # Cấu hình môi trường Conda
├── requirements.txt                    # Danh sách thư viện Python
├── LLM_USAGE.md                        # Nhật ký sử dụng các công cụ AI
├── slides.pdf                          # Slide thuyết trình đồ án (15 phút)
├── data/
│   ├── raw/                            # Dữ liệu gốc (SeoulBikeData.csv, dữ liệu không khí)
│   ├── interrim/                       # Dữ liệu trung gian
│   └── processed/                      # Dữ liệu đã làm sạch và ghép nối
├── src/                                # Các module Python tải, làm sạch và phân tích dữ liệu
├── notebooks/
│   ├── 01_collection_exploration.ipynb # Thu thập, khám phá dữ liệu (EDA), ghép nối & đặt câu hỏi
│   ├── 02_analysis.ipynb               # Tiền xử lý & phân tích chuyên sâu trả lời Q1 – Q5
│   └── 03_ml_question.ipynb            # Mô hình ML (Q6), phân tích lỗi, tổng kết & tự nhận xét
└── reports/figures/                    # Biểu đồ xuất ra
```

---

## 6. Hướng dẫn cài đặt & Chạy đồ án

### Bước 1: Tạo môi trường
```bash
# Cách 1: Sử dụng Conda
conda env create -f environment.yml
conda activate seoul-bike

# Cách 2: Sử dụng venv
python -m venv .venv
# Windows: .venv\Scripts\activate  |  Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
```

### Bước 2: Tải và chuẩn bị dữ liệu
```bash
python -m src.download_data
python -m src.kethop_chatluong_khongkhi
```

### Bước 3: Chạy các Notebook theo đúng thứ tự
Mở JupyterLab hoặc VS Code và chạy lần lượt các tệp trong thư mục `notebooks/`:
1. `01_collection_exploration.ipynb` — Khám phá dữ liệu và xuất tệp `data/processed/seoul_bike_air_merged.csv`.
2. `02_analysis.ipynb` — Xem và chạy phân tích cho 5 câu hỏi Non-ML (Q1 – Q5).
3. `03_ml_question.ipynb` — Huấn luyện, đánh giá mô hình ML (Q6) và tổng kết đồ án.
