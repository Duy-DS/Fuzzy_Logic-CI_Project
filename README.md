# 🚦 Tối Ưu Hóa Hệ Thống Điều Khiển Đèn Giao Thông Bằng Logic Mờ (Fuzzy Logic)

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![SUMO](https://img.shields.io/badge/SUMO-Simulation-orange.svg)](https://eclipse.dev/sumo/)
[![Fuzzy Logic](https://img.shields.io/badge/scikit--fuzzy-Fuzzy%20Logic-success.svg)](https://pythonhosted.org/scikit-fuzzy/)
[![Môn học](https://img.shields.io/badge/Course-Computational%20Intelligence-purple.svg)]()

## 📖 Tóm tắt dự án (Abstract)
Dự án này được thực hiện trong khuôn khổ học phần **Trí tuệ tính toán (Computational Intelligence - CI)**. Mục tiêu cốt lõi của nghiên cứu là thiết kế, triển khai và đánh giá hiệu năng của một hệ thống điều khiển đèn tín hiệu giao thông thông minh dựa trên **Logic Mờ (Fuzzy Logic)**. 

Bằng cách sử dụng phần mềm mô phỏng giao thông mã nguồn mở **SUMO (Simulation of Urban MObility)** kết hợp với thư viện điều khiển **TraCI**, nghiên cứu tiến hành đánh giá đối chứng (benchmark) giữa hệ thống điều khiển đèn giao thông có chu kỳ tĩnh (Static System) và hệ thống điều khiển thích ứng theo thời gian thực (Fuzzy Logic System) qua 9 kịch bản lưu lượng xe phức tạp khác nhau.

## 🎯 Mục tiêu nghiên cứu
1. **Xây dựng bộ điều khiển mờ (Fuzzy Controller):** Nhận đầu vào là số lượng xe đang tới (Arrival) và chiều dài hàng đợi (Queue) để quyết định thời lượng đèn xanh tối ưu.
2. **Mô phỏng thực tế:** Xây dựng sa bàn ngã tư độc lập (`cross.net.xml`) và áp dụng các dòng phương tiện biến thiên liên tục.
3. **Đánh giá hiệu năng:** Thu thập và phân tích dữ liệu về thời gian chờ trung bình (Waiting Time) và chiều dài hàng đợi (Queue Length) để chứng minh tính ưu việt của giải pháp mờ.

## 🗂 Cấu trúc Kho lưu trữ (Repository Structure)

Dự án được phân chia thành các module rõ ràng nhằm đảm bảo tính tái sử dụng và dễ dàng mở rộng:

```text
📦 Fuzzy_Logic-CI_Project
 ┣ 📂 Scenarios_for_using_static_sys/      # Kịch bản mô phỏng cho hệ thống tĩnh
 ┣ 📂 Scenarios_for_using_fuzzy_logic/     # Kịch bản mô phỏng cho hệ thống Logic mờ
 ┣ 📂 Output/                              # (Được tạo tự động) Nơi lưu kết quả XML sau khi chạy
 ┣ 📂 Graph/                               # (Được tạo tự động) Nơi lưu các biểu đồ phân tích
 ┣ 📜 cross.net.xml & ngatu.net.xml        # Tệp cấu hình mạng lưới đường/ngã tư (Sa bàn SUMO)
 ┣ 📜 fuzzy_controller.py                  # Cốt lõi của bộ điều khiển Logic mờ (Mamdani Inference)
 ┣ 📜 main.py                              # Tích hợp hệ thống Mờ với SUMO thông qua TraCI
 ┣ 📜 generate_scenarios_*.py              # Các script sinh tự động 9 kịch bản lưu lượng
 ┣ 📜 run_static_experiments.py            # Chạy tự động hàng loạt mô phỏng cho hệ thống tĩnh
 ┣ 📜 analyzer_all_scenarios_*.py          # Script phân tích file XML và trực quan hóa (Bar charts)
 ┣ 📜 data_analyzer.py                     # Script tính toán thời gian chờ & vẽ biểu đồ hàng đợi
 ┣ 📜 test_traci.ipynb                     # Notebook kiểm tra biến môi trường và kết nối SUMO
 ┣ 📜 requirements.txt                     # Các thư viện Python phụ thuộc
 ┗ 📜 diary.md                             # Nhật ký tiến độ thực hiện dự án c��a nhóm

```

## Yêu cầu hệ thống

Để vận hành mã nguồn, hệ thống của bạn cần cài đặt:

1. Python 3.8+

2. Phần mềm SUMO (Eclipse SUMO): Yêu cầu thiết lập biến môi trường SUMO_HOME trỏ tới thư mục cài đặt SUMO.

3. Các thư viện Python chuyên dụng. Cài đặt nhanh thông qua pip: pip install -r requirements.txt

Lưu ý: Có thể chạy tệp test_traci.ipynb để đảm bảo hệ thống đã nhận diện được đường dẫn SUMO_HOME và thư viện traci.

## 🚀 Hướng dẫn vận hành

Quy trình thực nghiệm được chia làm 4 bước tuần tự theo chuẩn nghiên cứu:

### Bước 1: Sinh kịch bản

Tạo 9 kịch bản với các mức lưu lượng xe khác nhau (từ rất thấp đến ách tắc):

python generate_scenarios_static_sys.py

python generate_scenarios_fuzzy_logic.py

### Bước 2: Khởi chạy mô phỏng Hệ thống Tĩnh 

Hệ thống sẽ chạy ngầm (không cần giao diện GUI để tối ưu tốc độ) và xuất kết quả ra thư mục Output/static_sys:

python run_static_experiments.py

### Bước 3: Khởi chạy mô phỏng Hệ thống Logic Mờ

Mô phỏng bộ điều khiển thông minh tự động thay đổi pha đèn dựa vào lưu lượng thời gian thực:

python main.py

### Bước 4: Phân tích Dữ liệu và Trực quan hóa

Phân tích thời gian chờ trung bình, vẽ biểu đồ so sánh và lưu hình ảnh chất lượng cao vào thư mục Graph:

python analyzer_all_scenarios_static_sys.py

python analyzer_all_scenarios_fuzzy_logic_sys.py

(Tùy chọn) Chạy data_analyzer.py để xem diễn biến hàng đợi theo thời gian

python data_analyzer.py

## Phương pháp & Kết quả

### Biến ngôn ngữ:

- Đầu vào 1: Arrival (Số xe đến) - Tập mờ: F (Ít), MY (Trung bình), TMY (Nhiều).

- Đầu vào 2: Queue (Hàng đợi) - Tập mờ: S (Ngắn), M (Trung bình), L (Dài).

- Đầu ra: Green Duration (Thời gian đèn xanh) - Từ 0 đến 60 giây.

### Suy luận mờ: Áp dụng mô hình Mamdani và phương pháp giải mờ Trọng tâm qua một ma trận 9 luật IF-THEN.

Kết quả dự kiến: Biểu đồ đối chứng (Graph/Compare_All_Scenarios.png) sẽ cho thấy sự sụt giảm rõ rệt về thời gian chờ trung bình (giây/xe) của hệ thống Logic Mờ so với hệ thống đèn tín hiệu tĩnh truyền thống, đặc biệt trong các kịch bản lưu lượng biến động mạnh hoặc giờ cao điểm.

## Nhóm nghiên cứu & Đóng góp

Dự án được thực hiện bởi tập thể sinh viên chuyên ngành, với sự phân chia nhiệm vụ rõ ràng:

- Thành viên 1: Thiết kế tập luật và không gian nền Logic mờ.

- Thành viên 2: Lập trình lõi fuzzy_controller.py.

- Thành viên 3: Xây dựng sa bàn và kịch bản thực nghiệm trên SUMO.

- Thành viên 4: Tích hợp hệ thống, thiết lập TraCI và vòng lặp mô phỏng chính.

- Thành viên 5: Viết các công cụ phân tích dữ liệu khoa học (data_analyzer.py).

Xem chi tiết tiến độ tại diary.md.

## 👤 Tác giả (Author)
* **Tên/Nickname:** Duy-DS; nguyenthanhdat180905-cloud; TonOfWeight072501; nguyen-cong-tri; CHIVY2005
* **Github:** 

[Duy-DS](https://github.com/Duy-DS)

[nguyenthanhdat180905-cloud](https://github.com/nguyenthanhdat180905-cloud)

[TonOfWeight072501](https://github.com/TonOfWeight072501)

[nguyen-cong-tri](https://github.com/nguyen-cong-tri)

[CHIVY2005](https://github.com/CHIVY2005)

© 2026. Dự án mã nguồn mở dành cho mục đích giáo dục và nghiên cứu học thuật.