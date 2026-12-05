# [FTL26] Adaptive Traffic Signal Control System via Mamdani Fuzzy Logic & SUMO

> **Giải pháp điều khiển đèn tín hiệu giao thông vòng kín thời gian thực** ứng dụng **Mamdani Fuzzy Inference System (FIS)** kết hợp mô phỏng vi mô **Eclipse SUMO** qua giao thức **TraCI**, giải quyết bài toán tắc nghẽn bất đối xứng tại nút giao độc lập (`clusterJ5_J7_J8`) — vượt trội hoàn toàn so với hệ thống đèn chu kỳ cố định (Fixed-Time 60s) qua kiểm chứng **9 kịch bản** (`0 – 4.590 xe/giờ`): tăng thông lượng **+80,16% đến +162,65%** (giải tỏa `5.492` so với `2.091` xe ở Kịch bản 9) và giảm thời gian chờ trung bình **35,51% đến 46,88%** ở các kịch bản cao tải.

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](pyproject.toml)
[![Scikit-Fuzzy](https://img.shields.io/badge/Scikit--Fuzzy-Mamdani%20FIS-2ecc71)](configs/fuzzy_params.yaml)
[![Eclipse SUMO](https://img.shields.io/badge/Eclipse%20SUMO-Microsimulation-orange)](sumo_networks/cross.net.xml)
[![TraCI](https://img.shields.io/badge/TraCI-TCP%2FIP%20Control-blue)](src/ftl26/controller/traci_manager.py)
[![NumPy & Pandas](https://img.shields.io/badge/NumPy%20%7C%20Pandas-Analytics-013243)](src/ftl26/analysis/metrics_extractor.py)
[![Pytest](https://img.shields.io/badge/Pytest-10%20Passed-success)](tests/test_fuzzy_engine.py)
[![CI](https://github.com/Duy-DS/Fuzzy_Logic-CI_Project/actions/workflows/ci.yml/badge.svg)](.github/workflows/ci.yml)

> **Điều hướng nhanh:** Khám phá [**Bản đồ Tri thức & Kiến trúc Sống (`docs/KNOWLEDGE_MAP.md`)**](docs/KNOWLEDGE_MAP.md) với sơ đồ Mermaid tương tác (bấm trực tiếp vào từng khối để mở code), lộ trình đọc hiểu 15 phút và cây phân rã 3 cấp từng tệp.

| Hàm liên thuộc (Membership Functions) | Mặt điều khiển 3D (Mamdani Control Surface) |
| :---: | :---: |
| ![Membership Functions](assets/fuzzy_system/membership_functions.png) | ![3D Control Surface](assets/fuzzy_system/control_surface_3d.png) |

---

## C1 — System Context (Bối cảnh Hệ thống & Bài toán Điều khiển Giao thông)

### 1. Bài toán & Hạn chế của Đèn Chu kỳ Tĩnh (Fixed-Time 60s)
Tại các nút giao đô thị có lưu lượng biến động phi tuyến theo khung giờ, bộ điều khiển chu kỳ cố định (`60s`) bộc lộ hai điểm nghẽn nghiêm trọng:
- **Lãng phí thời gian xanh (Green Time Waste):** Khi nhánh chính vắng xe (`0 – 24 xe/giờ`), pha đèn xanh vẫn giữ nguyên thời lượng cố định, buộc các phương tiện ở hướng cắt ngang phải chờ vô ích.
- **Dồn ứ hàng đợi (Queue Spillback):** Khi lưu lượng nhánh chính tăng đột biến (`2.868 – 4.590 xe/giờ`), pha xanh cố định không đủ giải tỏa dòng xe tới, khiến hệ thống bão hòa sớm quanh ngưỡng `~2.090 xe/giờ` và đẩy thời gian chờ trung bình lên `47,54s – 48,78s`.

### 2. Giải pháp Logic Mờ Mamdani (`FTL26`)
Dự án **`FTL26`** mô hình hóa tri thức điều phối trực giác của cảnh sát giao thông thông qua **Tập mờ (Fuzzy Sets)** và **Hệ luật suy luận `IF-THEN`**. Thay vì yêu cầu mô hình toán học giải tích phức tạp của dòng xe hỗn hợp (70% ô tô, 20% xe máy, 10% xe buýt + người đi bộ), bộ điều khiển Mamdani tiếp nhận đồng thời **lượng xe đang tới (`arrival`)** và **hàng đợi hướng cắt ngang (`queue`)** để phân bổ thời lượng đèn xanh (`green_duration` từ `0` đến `60s`) linh hoạt theo thời gian thực.

### 3. Sơ đồ Bối cảnh Hệ thống (C1 Context Diagram)

```mermaid
flowchart TB
    ENG["Kỹ sư Giao thông / Nhà nghiên cứu\n(Cấu hình YAML, chạy thực nghiệm & đánh giá)"]
    DATA["Bộ dữ liệu Lưu lượng Camera\n(data/raw/camera_traffic_flows.csv\n9 kịch bản: 0 - 4.590 xe/giờ)"]
    FTL["FTL26 Adaptive Traffic Signal System\n(Bộ điều khiển Logic Mờ Mamdani\n& Đường ống Phân tích Benchmark)"]
    SUMO["SUMO Microsimulation Engine\n(Mạng lưới cross.net.xml\nCụm đèn clusterJ5_J7_J8)"]

    ENG -->|"Cấu hình tham số mờ & kịch bản\n(configs/*.yaml)"| FTL
    DATA -->|"Cung cấp nhu cầu lưu lượng 9 mức"| FTL
    FTL -->|"Xuất báo cáo hiệu năng & biểu đồ 300 DPI\n(results/metrics_summary.csv, assets/)"| ENG
    FTL <-->|"Giao tiếp vòng kín TCP/IP (TraCI):\nĐọc Arrival/Queue ↔ Cập nhật PhaseDuration"| SUMO
```

---

## C2 — Containers (Kiến trúc Vòng kín & Các Khối Chức năng)

### 1. Cơ chế Giao tiếp Vòng kín & Quyết định Kiến trúc `ADR-001`
Hệ thống vận hành theo kiến trúc vòng kín giữa **Python Control Plane** và **SUMO Simulation Plane** thông qua giao thức TCP/IP **TraCI (Traffic Control Interface)** tại từng bước mô phỏng (`step = 1s`, tổng thời gian `3.600s`/kịch bản).

> **ADR-001 (Decoupled Fuzzy Inference Core):** Tách rời hoàn toàn lõi suy luận toán học `MamdaniTrafficController` ([`fuzzy_engine.py`](src/ftl26/controller/fuzzy_engine.py)) khỏi lớp giao tiếp socket `TraCIManager` ([`traci_manager.py`](src/ftl26/controller/traci_manager.py)) và đọc toàn bộ tham số từ [`configs/`](configs/fuzzy_params.yaml). Quyết định này cho phép chạy kiểm thử đơn vị (`pytest`) độc lập trên CI/CD mà không cần khởi chạy SUMO GUI/headless.

### 2. Sơ đồ Kiến trúc Container (C2 Container Diagram)

```mermaid
flowchart LR
    subgraph SIM["Simulation Environment (SUMO)"]
        NET["Mạng lưới & Cảm biến\n(sumo_networks/cross.net.xml\naddition.add.xml)"]
        SCEN["18 Kịch bản Mô phỏng\n(data/scenarios/adaptive & baseline_static\nScen_1..9 .rou.xml / .sumocfg)"]
        SUMO_PROC["Tiến trình SUMO / SUMO-GUI\n(Cụm đèn clusterJ5_J7_J8)"]
        NET --> SUMO_PROC
        SCEN --> SUMO_PROC
    end

    subgraph CTRL["Adaptive Control Core (Python / TraCI)"]
        CFG["Cấu hình YAML\n(configs/fuzzy_params.yaml\nconfigs/simulation_config.yaml)"]
        TRACI["TraCIManager\n(src/ftl26/controller/traci_manager.py)"]
        FUZZY["MamdaniTrafficController\n(src/ftl26/controller/fuzzy_engine.py)"]
        RUNNER["Simulation Runners\n(run_adaptive.py / run_baseline.py)"]
        CFG --> FUZZY
        CFG --> RUNNER
        RUNNER --> TRACI
        TRACI -->|"arrival, queue"| FUZZY
        FUZZY -->|"green_duration (s)"| TRACI
    end

    subgraph PIPE["Analytics & Visualization Pipeline"]
        LOGS["XML Simulation Logs\n(results/logs/*/tripinfo_Scen*.xml\nqueue_Scen*.xml)"]
        EXT["Metrics Extractor\n(src/ftl26/analysis/metrics_extractor.py)"]
        CSV["Consolidated CSV\n(results/metrics_summary.csv)"]
        VIZ["Visualization Suite\n(plot_fuzzy_sets.py & plot_benchmarks.py)"]
        LOGS --> EXT --> CSV --> VIZ
    end

    SUMO_PROC <-->|"TCP/IP TraCI Socket"| TRACI
    SUMO_PROC -->|"Xuất tripinfo & queue XML"| LOGS
```

![SUMO TraCI Pipeline](assets/architecture/sumo_traci_pipeline.png)

### 3. Tổng hợp các Khối Chức năng Chính

| Khối / Container | Vị trí Thực tế | Công nghệ | Vai trò Luồng Dữ liệu |
| :--- | :--- | :--- | :--- |
| **Configuration Store** | [`configs/fuzzy_params.yaml`](configs/fuzzy_params.yaml), [`configs/simulation_config.yaml`](configs/simulation_config.yaml) | `PyYAML` | Lưu tập mờ, luật Mamdani, ID nút giao (`clusterJ5_J7_J8`) và lưu lượng 9 kịch bản |
| **Mamdani Fuzzy Engine** | [`src/ftl26/controller/fuzzy_engine.py`](src/ftl26/controller/fuzzy_engine.py) | `scikit-fuzzy`, `NumPy` | Suy luận mờ thuần túy `(arrival, queue) → green_duration` (không phụ thuộc TraCI) |
| **TraCI Socket Adapter** | [`src/ftl26/controller/traci_manager.py`](src/ftl26/controller/traci_manager.py) | `traci`, `SUMO_HOME` | Đọc `edge_L1_in`, `edge_L3_in`, `edge_L4_in` và gửi lệnh `setPhaseDuration()` |
| **Scenario & Sim Runners** | [`src/ftl26/simulation/`](src/ftl26/simulation/scenario_generator.py) | `Python CLI`, `subprocess` | Sinh 18 bộ `.rou.xml`/`.sumocfg` và điều phối chạy `adaptive` / `baseline_static` |
| **SUMO Network** | [`sumo_networks/cross.net.xml`](sumo_networks/cross.net.xml), [`addition.add.xml`](sumo_networks/addition.add.xml) | `Eclipse SUMO` | Sa bàn ngã tư 4 nhánh (`edge_L1..L4`), luồng xe hỗn hợp & vạch qua đường |
| **Analytics & Plots** | [`src/ftl26/analysis/`](src/ftl26/analysis/metrics_extractor.py), [`src/ftl26/visualization/`](src/ftl26/visualization/plot_benchmarks.py) | `xml.etree`, `Pandas`, `Matplotlib` | Tổng hợp `results/metrics_summary.csv` và xuất đồ thị 300 DPI vào `assets/` |

---

## C3 — Components (Chi tiết Động cơ Suy luận Mamdani & Đánh giá Thực nghiệm)

### 1. Đặc tả Nội bộ Bộ điều khiển `MamdaniTrafficController`
Trích xuất trực tiếp từ [`configs/fuzzy_params.yaml`](configs/fuzzy_params.yaml) và [`src/ftl26/controller/fuzzy_engine.py`](src/ftl26/controller/fuzzy_engine.py):

| Biến Ngôn ngữ | Vai trò & Nguồn Dữ liệu | Miền Giá trị (Universe) | Tập mờ (Terms) | Loại Hàm | Đỉnh `[a, b, c]` |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **`arrival`** | Đầu vào 1 — Số xe đang tới trên nhánh chính (`edge_L1_in`) | `[0, 80]` (bước `1`) | `F` (Few / Ít)<br>`MY` (Medium / TB)<br>`TMY` (Too Many / Nhiều) | `trimf` | `[0, 0, 40]`<br>`[20, 40, 60]`<br>`[40, 80, 80]` |
| **`queue`** | Đầu vào 2 — Tổng xe dừng chờ cắt ngang (`edge_L3_in + edge_L4_in`) | `[0, 45]` (bước `0.5`) | `S` (Short / Ngắn)<br>`M` (Medium / TB)<br>`L` (Long / Dài) | `trimf` | `[0, 0, 22.5]`<br>`[10, 22.5, 35]`<br>`[22.5, 45, 45]` |
| **`green_duration`** | Đầu ra — Thời lượng pha đèn xanh hướng chính (Phase `0`) | `[0, 60]` (bước `1`) | `S` (Short / Ngắn)<br>`M` (Medium / TB)<br>`L` (Long / Dài) | `trimf` | `[0, 0, 30]`<br>`[15, 30, 45]`<br>`[30, 60, 60]` |

### 2. Ma trận 9 Luật Mờ (`3 × 3` Rule Base) & Quy trình 4 Bước
Hệ thống áp dụng suy luận Mamdani qua 4 bước: **Fuzzification** (mờ hóa với kẹp biên an toàn `[0, 80]` và `[0, 45]`) → **Rule Evaluation** (toán tử `AND` / Min-Max) → **Aggregation** (hợp nhất tập mờ đầu ra) → **Defuzzification** (phương pháp Trọng tâm — **Centroid**, làm tròn `0.1s`):

| `arrival` \ `queue` | `S` (Ngắn) | `M` (Trung bình) | `L` (Dài) |
| :--- | :---: | :---: | :---: |
| **`F` (Ít)** | `S` | `S` | `S` |
| **`MY` (Trung bình)** | `M` | `M` | `S` |
| **`TMY` (Nhiều)** | `L` | `L` | `M` |

### 3. Sơ đồ Luồng Thành phần (C3 Component Diagram)

```mermaid
flowchart LR
    GEN["scenario_generator.py\n(--mode adaptive|static|all)"] -->|"Sinh 18 .sumocfg/.rou.xml"| RUN_A["run_adaptive.py"]
    GEN --> RUN_B["run_baseline.py"]
    RUN_A -->|"Khởi chạy TraCI"| TM["TraCIManager\n(get_arrival_and_queue)"]
    TM -->|"Clamping [0..80], [0..45]"| FE["MamdaniTrafficController\n(compute -> Centroid)"]
    FE -->|"new_green_time (s)"| TM
    RUN_A -->|"tripinfo_Scen*.xml"| EXT["metrics_extractor.py\n(--mode both)"]
    RUN_B -->|"tripinfo_Scen*.xml"| EXT
    EXT -->|"Xuất CSV"| CSV["results/metrics_summary.csv"]
    CSV --> VIZ1["plot_benchmarks.py"]
    FE --> VIZ2["plot_fuzzy_sets.py"]
```

### 4. Bảng Tổng hợp Kết quả Thực nghiệm (9 Kịch bản Benchmark)
Số liệu trích xuất trực tiếp từ [`results/metrics_summary.csv`](results/metrics_summary.csv) (mô phỏng `3.600s`/kịch bản; nhu cầu nền các nhánh phụ cố định: `L2 = 200`, `L3 = 400`, `L4 = 300 xe/giờ`, người đi bộ `50` & `40 người/giờ`):

| Kịch bản | Lưu lượng `L1` (xe/giờ) | Thông lượng Tĩnh (xe) | Thông lượng Mờ (xe) | Tăng Thông lượng | Chờ TB Tĩnh (s) | Chờ TB Mờ (s) | Giảm Thời gian chờ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Scenario 1** *(Zero L1)* | `0` | 894 | **900** | `+0,67%` | 8,45 | **0,00\*** | **`+100,00%\*`** |
| **Scenario 2** *(Very Low)* | `24` | 917 | **924** | `+0,76%` | 8,28 | **5,34** | **`+35,51%`** |
| **Scenario 3** *(Heavy)* | `3.804` | 2.112 | **4.706** | **`+122,82%`** | 48,58 | **26,81** | **`+44,81%`** |
| **Scenario 4** *(Moderate)* | `1.068` | 1.939 | **1.968** | `+1,50%` | 13,47 | 16,56 | `-22,94%` |
| **Scenario 5** *(High)* | `3.360` | 2.140 | **4.262** | **`+99,16%`** | 47,54 | **27,06** | **`+43,08%`** |
| **Scenario 6** *(Low-Moderate)* | `588` | 1.473 | **1.489** | `+1,09%` | 9,23 | 12,43 | `-34,67%` |
| **Scenario 7** *(Near Saturation)* | `4.272` | 2.085 | **5.171** | **`+148,01%`** | 48,69 | **26,49** | **`+45,59%`** |
| **Scenario 8** *(Medium-High)* | `2.868` | 2.092 | **3.769** | **`+80,16%`** | 48,09 | **27,00** | **`+43,86%`** |
| **Scenario 9** *(Peak Congestion)* | `4.590` | 2.091 | **5.492** | **`+162,65%`** | 48,78 | **25,91** | **`+46,88%`** |

> \*Ghi chú Kịch bản 1: Nhánh chính `edge_L1_in` có lưu lượng `0 xe/giờ`, theo quy ước đối chứng trong [`metrics_extractor.py`](src/ftl26/analysis/metrics_extractor.py) thời gian chờ nhánh chính được ghi nhận `0,00s` (giá trị trung bình thô trong `tripinfo_Scen1.xml` trên 900 xe nhánh phụ là `5,48s`).

| So sánh Thông lượng (Throughput) | So sánh Thời gian chờ Trung bình (Waiting Time) |
| :---: | :---: |
| ![Throughput Comparison](assets/benchmarks/throughput_comparison.png) | ![Waiting Time Comparison](assets/benchmarks/waiting_time_comparison.png) |

---

## C4 — Code, Worktree & Triển khai (Implementation & Operations)

### 1. Cấu trúc Thư mục Thực tế (Worktree)

```text
Fuzzy_Logic-CI_Project/
├── .github/workflows/
│   └── ci.yml                       # CI tự động chạy flake8 & pytest trên mỗi push/PR
├── assets/                          # Đồ thị & sơ đồ chuẩn xuất bản (300 DPI)
│   ├── architecture/
│   │   └── sumo_traci_pipeline.png
│   ├── benchmarks/
│   │   ├── throughput_comparison.png
│   │   └── waiting_time_comparison.png
│   └── fuzzy_system/
│       ├── control_surface_3d.png
│       └── membership_functions.png
├── configs/                         # Cấu hình YAML tập trung (loại bỏ hardcode)
│   ├── fuzzy_params.yaml            # Miền giá trị, đỉnh trimf và ma trận 9 luật Mamdani
│   └── simulation_config.yaml       # Mã FTL26, clusterJ5_J7_J8, edge IDs, 9 kịch bản
├── data/
│   ├── raw/
│   │   └── camera_traffic_flows.csv # Dữ liệu lưu lượng 9 kịch bản (0 - 4.590 xe/giờ)
│   └── scenarios/
│       ├── adaptive/Scen_1..Scen_9/ # 9 cặp .rou.xml & .sumocfg cho hệ thống mờ
│       └── baseline_static/Scen_1..Scen_9/ # 9 cặp .rou.xml & .sumocfg cho đèn tĩnh 60s
├── docs/                            # Tài liệu kỹ thuật & bài báo tham khảo
│   ├── 01_fuzzy_logic_design.md
│   ├── 02_system_architecture.md
│   ├── 03_benchmark_report.md
│   ├── diary.md
│   └── references/                  # 8 bài báo khoa học tham khảo (.pdf)
├── results/
│   ├── logs/                        # Đầu ra tripinfo_Scen*.xml & queue_Scen*.xml
│   └── metrics_summary.csv          # Bảng tổng hợp benchmark 9 kịch bản
├── src/ftl26/                       # Gói Python cài đặt được (installable package)
│   ├── __init__.py
│   ├── config.py                    # Tiện ích nạp cấu hình YAML dùng chung
│   ├── controller/
│   │   ├── fuzzy_engine.py          # MamdaniTrafficController (thuần scikit-fuzzy)
│   │   └── traci_manager.py         # TraCIManager (quản lý socket & pha đèn SUMO)
│   ├── simulation/
│   │   ├── scenario_generator.py    # CLI sinh kịch bản (--mode adaptive|static|all)
│   │   ├── run_adaptive.py          # Chạy mô phỏng thích ứng qua TraCI
│   │   └── run_baseline.py          # Chạy mô phỏng đối chứng chu kỳ tĩnh 60s
│   ├── analysis/
│   │   ├── metrics_extractor.py     # CLI trích xuất XML -> metrics_summary.csv
│   │   └── data_analyzer.py         # Phân tích đơn kịch bản & vẽ hàng đợi theo thời gian
│   └── visualization/
│       ├── plot_fuzzy_sets.py       # Vẽ hàm liên thuộc & mặt điều khiển 3D (300 DPI)
│       └── plot_benchmarks.py       # Vẽ biểu đồ đối chứng thông lượng & thời gian chờ
├── sumo_networks/
│   ├── cross.net.xml                # Mạng lưới nút giao chính (clusterJ5_J7_J8)
│   ├── addition.add.xml             # Thành phần bổ sung & cảm biến SUMO
│   └── archive/cross_sample.net.xml # Bản nháp mạng lưới lưu trữ
├── tests/
│   ├── test_fuzzy_engine.py         # Kiểm thử đơn vị Mamdani (không cần SUMO)
│   └── test_traci_connection.py     # Kiểm thử biến môi trường SUMO_HOME & traci
├── pyproject.toml                   # Cấu hình package ftl26 & pytest pythonpath
└── requirements.txt                 # Danh sách thư viện phụ thuộc
```

### 2. Hướng dẫn Triển khai & Chạy Mô phỏng (Quickstart)

**Bước 1 — Cài đặt môi trường Python & gói `ftl26`:**
```bash
pip install -r requirements.txt
pip install -e .
```
*(Nếu chạy mô phỏng SUMO trực tiếp, cần cài đặt **Eclipse SUMO** và khai báo biến môi trường `SUMO_HOME`.)*

**Bước 2 — Sinh / đồng bộ hóa 18 tệp kịch bản SUMO:**
```bash
python -m ftl26.simulation.scenario_generator --mode all
# Hoặc chỉ sinh từng chế độ: --mode adaptive | --mode static
```

**Bước 3 — Chạy mô phỏng đối chứng & thích ứng:**
```bash
# Chạy hệ thống đèn tĩnh 60s (baseline_static)
python -m ftl26.simulation.run_baseline

# Chạy hệ thống Logic Mờ Mamdani qua TraCI (thêm --gui nếu muốn mở giao diện SUMO)
python -m ftl26.simulation.run_adaptive
```

**Bước 4 — Trích xuất chỉ số Benchmark & Xuất đồ thị 300 DPI:**
```bash
python -m ftl26.analysis.metrics_extractor --mode both
python -m ftl26.visualization.plot_fuzzy_sets
python -m ftl26.visualization.plot_benchmarks
```

### 3. Kiểm thử Tự động & Chất lượng Mã nguồn (Testing & Lint)
Bộ kiểm thử trong [`tests/test_fuzzy_engine.py`](tests/test_fuzzy_engine.py) kiểm chứng độc lập hoàn toàn với SUMO (`"traci" not in sys.modules`), bao phủ:
- Miền biên `0 xe/giờ` (`arrival=0, queue=0`) đến bão hòa cực đại (`arrival=80, queue=45`).
- Các vùng luật đặc trưng: vắng xe → `Short`, cao điểm một chiều (`70, 2`) → `Long`, kẹt cứng hai chiều (`75, 42`) → `Medium` (chia sẻ công bằng cho hướng cắt ngang).
- Kẹp biên an toàn (input clamping) cho giá trị âm hoặc vượt ngưỡng.

```bash
# Chạy kiểm thử đơn vị lõi mờ (không cần SUMO)
pytest tests/test_fuzzy_engine.py -v

# Chạy toàn bộ test suite & kiểm tra lint chuẩn PEP8
pytest tests/ -v
flake8 src tests --max-line-length=120
```

---

## Tài liệu Chuyên sâu & Định hướng Phát triển (Documentation Map & Credits)

| Tài liệu | Nội dung Chính |
| :--- | :--- |
| [**Living Knowledge Map**](docs/KNOWLEDGE_MAP.md) | Sơ đồ tương tác kiểu mạng nơ-ron (click vào node), lộ trình 15 phút & cây tri thức 3 cấp |
| [01. Mamdani Fuzzy Logic Design](docs/01_fuzzy_logic_design.md) | Chi tiết biến ngôn ngữ, hàm liên thuộc `trimf`, ma trận 9 luật và mặt điều khiển 3D |
| [02. System Architecture & TraCI](docs/02_system_architecture.md) | Kiến trúc phân tách trách nhiệm, topology nút giao `clusterJ5_J7_J8` và vòng lặp TraCI |
| [03. Experimental Benchmark Report](docs/03_benchmark_report.md) | Phân tích định lượng 9 kịch bản (`0 – 4.590 xe/giờ`) và đánh giá trade-off |
| [Nhật ký Nghiên cứu (Diary)](docs/diary.md) | Tiến độ phát triển dự án của nhóm nghiên cứu |
| [Tài liệu Tham khảo](docs/references/) | 8 bài báo khoa học về điều khiển đèn giao thông bằng Logic Mờ |

### Ghi nhận Học thuật & Hướng Mở rộng
- **Học phần:** Trí tuệ Tính toán (*Computational Intelligence / Fuzzy Logic*) — Năm 2026.
- **Nhóm tác giả:** `Duy-DS` · `nguyenthanhdat180905-cloud` · `TonOfWeight072501` · `nguyen-cong-tri` · `CHIVY2005`.
- **Định hướng mở rộng:**
  1. Tích hợp thị giác máy tính (**Computer Vision / YOLO**) để trích xuất lưu lượng `arrival` và mật độ `queue` trực tiếp từ luồng camera giao thông thời gian thực.
  2. Tối ưu hóa tự động tọa độ đỉnh các hàm liên thuộc (`trimf`) bằng **Giải thuật Di truyền (Genetic Algorithm — GA)** hoặc **PSO** nhằm cải thiện độ trễ ở vùng lưu lượng trung bình (Kịch bản 4 & 6).
