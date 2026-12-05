# [FTL26] Living Knowledge Map & Architecture Navigator

> **Bản đồ Tri thức Sống (Living Knowledge Map)** cho dự án **`[FTL26]` — Adaptive Traffic Signal Control System via Mamdani Fuzzy Logic & SUMO**. Tài liệu này cung cấp cái nhìn **Top-Down Progressive Disclosure** từ sơ đồ tương tác kiểu mạng nơ-ron (click trực tiếp vào từng nút để mở mã nguồn/cấu hình), lộ trình tiếp cận 15 phút, đến cây phân cấp 3 cấp bóc tách từng tệp và ma trận kiểm thử.

---

## Phần 1: Mạng lưới Liên kết Kiểu "Nơ-ron" (Interactive Neural Knowledge Graph)

> **Hướng dẫn:** Trên GitHub, bấm trực tiếp vào bất kỳ khối (node) nào trên sơ đồ bên dưới để mở tệp mã nguồn, cấu hình hoặc kịch bản tương ứng.

```mermaid
flowchart TB
    subgraph L1["1. Tầng Hạ tầng Mô phỏng & Kịch bản (sumo_networks/ & data/)"]
        NET["cross.net.xml\n(clusterJ5_J7_J8, edge_L1..L4)"]
        ADD["addition.add.xml\n(Detector & Visual Elements)"]
        RAW["camera_traffic_flows.csv\n(9 kịch bản: 0 - 4.590 xe/h)"]
        SCEN_A["data/scenarios/adaptive/\n(Scen_1..9 .sumocfg/.rou.xml)"]
        SCEN_S["data/scenarios/baseline_static/\n(Scen_1..9 .sumocfg/.rou.xml)"]
    end

    subgraph L2["2. Tầng Cấu hình Trung tâm (configs/ & config.py)"]
        YAML_F["configs/fuzzy_params.yaml\n(Universes, trimf, 9 Rules)"]
        YAML_S["configs/simulation_config.yaml\n(TLS ID, Edges, 60s, Flows)"]
        CFG_PY["src/ftl26/config.py\n(load_yaml_config)"]
    end

    subgraph L3["3. Tầng Lõi Điều khiển Mờ & Giao tiếp Thời gian thực (controller/ & simulation/)"]
        GEN["scenario_generator.py\n(--mode adaptive|static|all)"]
        FUZZY["fuzzy_engine.py\n(MamdaniTrafficController)"]
        TRACI["traci_manager.py\n(TraCIManager Socket)"]
        RUN_A["run_adaptive.py\n(Closed-Loop TraCI Runner)"]
        RUN_B["run_baseline.py\n(Static 60s Headless Runner)"]
    end

    subgraph L4["4. Tầng Phân tích KPI, Trực quan hóa & Kiểm thử (analysis/, visualization/, tests/)"]
        LOGS["results/logs/\n(tripinfo_Scen*.xml, queue_Scen*.xml)"]
        EXT["metrics_extractor.py\n(XML -> metrics_summary.csv)"]
        DATA_A["data_analyzer.py\n(Single-Run Queue Analyzer)"]
        CSV["results/metrics_summary.csv\n(9-Scenario KPI Table)"]
        VIZ_F["plot_fuzzy_sets.py\n(MFs & 3D Control Surface)"]
        VIZ_B["plot_benchmarks.py\n(Throughput & Wait Charts)"]
        TEST_F["tests/test_fuzzy_engine.py\n(9 Unit/Boundary Tests)"]
        TEST_T["tests/test_traci_connection.py\n(SUMO_HOME & TraCI Check)"]
    end

    RAW --> YAML_S
    YAML_F --> CFG_PY
    YAML_S --> CFG_PY
    CFG_PY --> GEN
    CFG_PY --> FUZZY
    CFG_PY --> RUN_A
    CFG_PY --> RUN_B
    GEN --> SCEN_A
    GEN --> SCEN_S
    NET --> SCEN_A
    NET --> SCEN_S
    ADD --> SCEN_A
    ADD --> SCEN_S
    SCEN_A --> RUN_A
    SCEN_S --> RUN_B
    RUN_A <--> TRACI
    RUN_A --> FUZZY
    FUZZY --> VIZ_F
    RUN_A --> LOGS
    RUN_B --> LOGS
    LOGS --> EXT
    LOGS --> DATA_A
    EXT --> CSV
    CSV --> VIZ_B
    FUZZY -.->|"Unit Test (No SUMO)"| TEST_F
    TRACI -.->|"Integration Smoke Test"| TEST_T

    click NET "../sumo_networks/cross.net.xml" "Mở mạng lưới ngã tư SUMO cross.net.xml"
    click ADD "../sumo_networks/addition.add.xml" "Mở tệp thành phần bổ sung addition.add.xml"
    click RAW "../data/raw/camera_traffic_flows.csv" "Mở dữ liệu lưu lượng camera thô"
    click SCEN_A "../data/scenarios/adaptive" "Mở thư mục 9 kịch bản thích ứng"
    click SCEN_S "../data/scenarios/baseline_static" "Mở thư mục 9 kịch bản tĩnh 60s"
    click YAML_F "../configs/fuzzy_params.yaml" "Mở cấu hình tập mờ và 9 luật Mamdani"
    click YAML_S "../configs/simulation_config.yaml" "Mở cấu hình mô phỏng SUMO"
    click CFG_PY "../src/ftl26/config.py" "Mở trình nạp YAML dùng chung"
    click GEN "../src/ftl26/simulation/scenario_generator.py" "Mở CLI sinh kịch bản SUMO"
    click FUZZY "../src/ftl26/controller/fuzzy_engine.py" "Mở lõi suy luận MamdaniTrafficController"
    click TRACI "../src/ftl26/controller/traci_manager.py" "Mở lớp giao tiếp TraCIManager"
    click RUN_A "../src/ftl26/simulation/run_adaptive.py" "Mở trình chạy mô phỏng thích ứng"
    click RUN_B "../src/ftl26/simulation/run_baseline.py" "Mở trình chạy đối chứng tĩnh 60s"
    click LOGS "../results/logs" "Mở thư mục log XML từ SUMO"
    click EXT "../src/ftl26/analysis/metrics_extractor.py" "Mở trình trích xuất metrics_summary.csv"
    click DATA_A "../src/ftl26/analysis/data_analyzer.py" "Mở trình phân tích đơn kịch bản"
    click CSV "../results/metrics_summary.csv" "Mở bảng tổng hợp kết quả 9 kịch bản"
    click VIZ_F "../src/ftl26/visualization/plot_fuzzy_sets.py" "Mở script vẽ MF và mặt điều khiển 3D"
    click VIZ_B "../src/ftl26/visualization/plot_benchmarks.py" "Mở script vẽ biểu đồ đối chứng"
    click TEST_F "../tests/test_fuzzy_engine.py" "Mở unit test cho bộ điều khiển mờ"
    click TEST_T "../tests/test_traci_connection.py" "Mở smoke test kết nối TraCI"
```

---

## Phần 2: Lộ trình Đọc hiểu Hệ thống trong 15 Phút (15-Minute Onboarding Path)

Dành cho thành viên mới, giảng viên hoặc reviewer muốn nắm trọn vẹn kiến trúc `FTL26` theo đúng thứ tự phụ thuộc dữ liệu:

| Thời lượng | Bước | Tệp / Tài nguyên Đọc | Mục tiêu Nắm bắt |
| :---: | :---: | :--- | :--- |
| **3 phút** | **1** | [`configs/fuzzy_params.yaml`](../configs/fuzzy_params.yaml) & [`configs/simulation_config.yaml`](../configs/simulation_config.yaml) | Nắm 3 biến ngôn ngữ (`arrival`, `queue`, `green_duration`), ma trận 9 luật, ID cụm đèn `clusterJ5_J7_J8` và 9 mức lưu lượng (`0 – 4.590 xe/h`). |
| **2 phút** | **2** | [`sumo_networks/cross.net.xml`](../sumo_networks/cross.net.xml) & [`data/scenarios/adaptive/Scen_9/Scen_9.sumocfg`](../data/scenarios/adaptive/Scen_9/Scen_9.sumocfg) | Hiểu cấu trúc ngã tư 4 nhánh (`edge_L1_in`..`edge_L4_in`), luồng xe hỗn hợp và đường dẫn tương đối `../../../../`. |
| **4 phút** | **3** | [`src/ftl26/controller/fuzzy_engine.py`](../src/ftl26/controller/fuzzy_engine.py) & [`tests/test_fuzzy_engine.py`](../tests/test_fuzzy_engine.py) | Hiểu cách `MamdaniTrafficController` tách rời hoàn toàn khỏi `traci`, thực hiện kẹp biên và giải mờ Centroid. |
| **3 phút** | **4** | [`src/ftl26/controller/traci_manager.py`](../src/ftl26/controller/traci_manager.py) & [`src/ftl26/simulation/run_adaptive.py`](../src/ftl26/simulation/run_adaptive.py) | Nắm vòng lặp điều khiển thời gian thực: bắt khoảnh khắc chuyển sang Phase `0`, đọc `arrival`/`queue` và gọi `setPhaseDuration()`. |
| **3 phút** | **5** | [`src/ftl26/analysis/metrics_extractor.py`](../src/ftl26/analysis/metrics_extractor.py) & [`results/metrics_summary.csv`](../results/metrics_summary.csv) | Xem cách trích xuất `tripinfo_Scen*.xml` thành bảng KPI 9 kịch bản (`+162,65%` thông lượng, `-46,88%` thời gian chờ tại Kịch bản 9). |

---

## Phần 3: Cây Tri thức Đóng/Mở Đa tầng (Multi-Level Collapsible Knowledge Tree)

<details open>
<summary><strong>Tầng 1: Infrastructure & Scenarios (Hạ tầng Mô phỏng SUMO & Kịch bản Thực nghiệm)</strong></summary>

<details>
<summary><code>sumo_networks/cross.net.xml</code> &amp; <code>sumo_networks/addition.add.xml</code> — Sa bàn Ngã tư Độc lập</summary>

1. **Vai trò & Vị trí trong luồng xử lý:** Cung cấp đồ thị đường bộ vật lý, hình học làn đường, vạch qua đường cho người đi bộ và logic pha đèn mặc định cho cả hai chế độ `adaptive` và `baseline_static`.
2. **Logic cốt lõi / Cấu trúc:** Định nghĩa nút giao trung tâm `clusterJ5_J7_J8` với 4 hướng tiếp cận (`edge_L1_in`, `edge_L2_in`, `edge_L3_in`, `edge_L4_in`) và các nhánh thoát tương ứng (`edge_L1_out`..`edge_L4_out`).
3. **Hợp đồng dữ liệu Đầu vào / Đầu ra:** Đầu vào cho tiến trình `sumo` / `sumo-gui` thông qua thẻ `<net-file>` và `<additional-files>` trong `.sumocfg`; xuất trạng thái xe mỗi giây qua TraCI.
4. **Tham số cấu hình liên kết:** Khai báo tại `configs/simulation_config.yaml` (`network.net_file`, `network.additional_file`, `network.tls_id: "clusterJ5_J7_J8"`, `network.static_cycle_seconds: 60`).
5. **Lý do thiết kế kỹ thuật:** Tách tệp mạng lưới ra thư mục `sumo_networks/` dùng chung thay vì nhân bản vào từng thư mục kịch bản; bản nháp cũ được lưu tại `sumo_networks/archive/cross_sample.net.xml`.
6. **Liên kết chéo:** [`cross.net.xml`](../sumo_networks/cross.net.xml) · [`addition.add.xml`](../sumo_networks/addition.add.xml) · [`docs/02_system_architecture.md`](02_system_architecture.md)

</details>

<details>
<summary><code>data/raw/camera_traffic_flows.csv</code> &amp; <code>data/scenarios/{adaptive,baseline_static}/Scen_1..9/</code> — 18 Bộ Kịch bản</summary>

1. **Vai trò & Vị trí trong luồng xử lý:** Lưu trữ dữ liệu lưu lượng đầu vào thô (`0 – 4.590 xe/giờ`) và 18 cặp tệp cấu hình SUMO (`.rou.xml` + `.sumocfg`) phục vụ chạy đối chứng song song.
2. **Logic cốt lõi / Phân bố lưu lượng:** Nhánh chính `edge_L1_in` biến thiên qua 9 mức `[0, 24, 3804, 1068, 3360, 588, 4272, 2868, 4590]` xe/giờ (phân nhánh `70%` đi thẳng, `15%` rẽ phải, `15%` rẽ trái); dòng xe hỗn hợp (`70%` car, `20%` moto, `10%` bus) và người đi bộ (`50` & `40 người/giờ`).
3. **Hợp đồng dữ liệu Đầu vào / Đầu ra:** Mỗi `Scen_i.sumocfg` trỏ tới `../../../../sumo_networks/cross.net.xml`, `Scen_i.rou.xml`, và xuất `tripinfo_Scen{i}.xml`, `queue_Scen{i}.xml` về `../../../../results/logs/{adaptive|baseline_static}/`.
4. **Tham số cấu hình liên kết:** Đồng bộ 100% với `configs/simulation_config.yaml` (`fixed_demand`, `scenarios`, `simulation.begin: 0`, `simulation.end: 3600`).
5. **Lý do thiết kế kỹ thuật:** Kịch bản 1 (`flow_L1 = 0`) bỏ qua thẻ `<flow id="flow_L1_KB1">` để tránh lỗi chia cho 0 hoặc sinh luồng rỗng trong SUMO.
6. **Liên kết chéo:** [`camera_traffic_flows.csv`](../data/raw/camera_traffic_flows.csv) · [`Scen_9.sumocfg`](../data/scenarios/adaptive/Scen_9/Scen_9.sumocfg) · [`scenario_generator.py`](../src/ftl26/simulation/scenario_generator.py)

</details>

</details>

<details>
<summary><strong>Tầng 2: Configuration Layer (Cấu hình YAML Tập trung &amp; Shared Loader)</strong></summary>

<details>
<summary><code>configs/fuzzy_params.yaml</code> — Đặc tả Không gian Nền, Hàm Liên thuộc &amp; 9 Luật Mờ</summary>

1. **Vai trò & Vị trí trong luồng xử lý:** Nguồn chân lý duy nhất (Single Source of Truth) cho toàn bộ tham số toán học của bộ điều khiển Mamdani, được nạp bởi `MamdaniTrafficController` và `plot_fuzzy_sets.py`.
2. **Logic cốt lõi / Công thức toán học:** Định nghĩa hàm liên thuộc tam giác `trimf(x; a, b, c)`:
   $$\mu_{\text{trimf}}(x; a, b, c) = \max\left(0, \min\left(\frac{x - a}{b - a}, \frac{c - x}{c - b}\right)\right)$$
3. **Hợp đồng dữ liệu Đầu vào / Đầu ra:** Cấu trúc YAML gồm `defuzzification: centroid`, `variables.{arrival, queue, green_duration}` (`min`, `max`, `step`, `membership_functions`), và danh sách 9 phần tử `rules`.
4. **Tham số cấu hình liên kết:**
   - `arrival`: `[0, 80, step=1]` — `F:[0,0,40]`, `MY:[20,40,60]`, `TMY:[40,80,80]`
   - `queue`: `[0, 45, step=0.5]` — `S:[0,0,22.5]`, `M:[10,22.5,35]`, `L:[22.5,45,45]`
   - `green_duration`: `[0, 60, step=1]` — `S:[0,0,30]`, `M:[15,30,45]`, `L:[30,60,60]`
5. **Lý do thiết kế kỹ thuật:** Loại bỏ hoàn toàn việc hardcode đỉnh tam giác và ma trận luật trong Python, giúp tinh chỉnh tập mờ hoặc thử nghiệm thuật toán tối ưu (như GA) mà không sửa mã nguồn.
6. **Liên kết chéo:** [`fuzzy_params.yaml`](../configs/fuzzy_params.yaml) · [`fuzzy_engine.py`](../src/ftl26/controller/fuzzy_engine.py) · [`docs/01_fuzzy_logic_design.md`](01_fuzzy_logic_design.md)

</details>

<details>
<summary><code>configs/simulation_config.yaml</code> &amp; <code>src/ftl26/config.py</code> — Cấu hình Mô phỏng &amp; Trình nạp YAML</summary>

1. **Vai trò & Vị trí trong luồng xử lý:** `simulation_config.yaml` tập trung hóa thông số mạng SUMO và 9 kịch bản; `config.py` (`get_project_root()`, `load_yaml_config()`) cung cấp hàm nạp đường dẫn an toàn dùng chung cho mọi module.
2. **Logic cốt lõi:** `get_project_root()` dùng `Path(__file__).resolve().parents[2]` để xác định gốc repo bất kể thư mục làm việc hiện tại (working directory).
3. **Hợp đồng dữ liệu Đầu vào / Đầu ra:** `load_yaml_config(relative_path, config_path=None) -> Dict[str, Any]`.
4. **Tham số cấu hình liên kết:** `project.code: "FTL26"`, `network.tls_id: "clusterJ5_J7_J8"`, `network.arrival_edge: "edge_L1_in"`, `network.queue_edges: ["edge_L3_in", "edge_L4_in"]`, `network.main_green_phase_index: 0`.
5. **Lý do thiết kế kỹ thuật:** Tránh lỗi `FileNotFoundError` khi chạy CLI từ thư mục con hoặc từ `pytest`.
6. **Liên kết chéo:** [`simulation_config.yaml`](../configs/simulation_config.yaml) · [`config.py`](../src/ftl26/config.py)

</details>

</details>

<details>
<summary><strong>Tầng 3: Fuzzy Control &amp; TraCI Core (Lõi Điều khiển Mờ &amp; Socket Giao tiếp SUMO)</strong></summary>

<details>
<summary><code>src/ftl26/controller/fuzzy_engine.py</code> — Động cơ Suy luận <code>MamdaniTrafficController</code></summary>

1. **Vai trò & Vị trí trong luồng xử lý:** Trái tim thuật toán của `FTL26`. Nhận số liệu giao thông tức thời và tính toán thời lượng đèn xanh tối ưu theo suy luận Mamdani.
2. **Logic cốt lõi / Công thức toán học:**
   - **Suy luận Min-Max Mamdani:** Với mỗi luật $k$, mức kích hoạt $w_k = \min(\mu_A(\text{arrival}), \mu_Q(\text{queue}))$, cắt tập mờ đầu ra $\mu_{G_k}'(y) = \min(w_k, \mu_{G_k}(y))$, và hợp nhất $\mu_{\text{agg}}(y) = \max_k \mu_{G_k}'(y)$.
   - **Giải mờ Trọng tâm (Centroid):**
     $$y^* = \frac{\int_{0}^{60} y \cdot \mu_{\text{agg}}(y)\,dy}{\int_{0}^{60} \mu_{\text{agg}}(y)\,dy}$$
3. **Hợp đồng dữ liệu Đầu vào / Đầu ra:** `compute(current_arrival: float, current_queue: float) -> float` trả về thời lượng đèn xanh (giây) làm tròn 1 chữ số thập phân (`round(..., 1)`).
4. **Tham số cấu hình liên kết:** Đọc trực tiếp từ `configs/fuzzy_params.yaml` (`variables`, `rules`, `defuzzification`).
5. **Lý do thiết kế kỹ thuật:** Không import `traci` hay `matplotlib` (tuân thủ `ADR-001`), đồng thời dùng `np.clip` kẹp biên `[0, 80]` và `[0, 45]` để xử lý lưu lượng bão hòa `4.590 xe/giờ` hoặc đầu vào âm mà không gây ngoại lệ `ValueError` trong `scikit-fuzzy`.
6. **Liên kết chéo:** [`fuzzy_engine.py`](../src/ftl26/controller/fuzzy_engine.py) · [`test_fuzzy_engine.py`](../tests/test_fuzzy_engine.py) · [`docs/01_fuzzy_logic_design.md`](01_fuzzy_logic_design.md)

</details>

<details>
<summary><code>src/ftl26/controller/traci_manager.py</code> — Lớp Giao tiếp <code>TraCIManager</code></summary>

1. **Vai trò & Vị trí trong luồng xử lý:** Đóng gói toàn bộ tương tác TCP/IP với SUMO thông qua `traci` và kiểm tra biến môi trường `SUMO_HOME`.
2. **Logic cốt lõi:** `ensure_sumo_tools_on_path()` gắn `SUMO_HOME/tools` vào `sys.path`; `TraCIManager` cung cấp các phương thức `start()`, `has_active_vehicles()`, `step()`, `get_current_phase()`, `get_arrival_and_queue()`, `set_phase_duration()`, `close()`.
3. **Hợp đồng dữ liệu Đầu vào / Đầu ra:** `get_arrival_and_queue() -> tuple[int, int]` trả về `(getLastStepVehicleNumber("edge_L1_in"), sum(getLastStepHaltingNumber(["edge_L3_in", "edge_L4_in"])))`.
4. **Tham số cấu hình liên kết:** `tls_id="clusterJ5_J7_J8"`, `arrival_edge="edge_L1_in"`, `queue_edges=["edge_L3_in", "edge_L4_in"]`, `use_gui=False`.
5. **Lý do thiết kế kỹ thuật:** `close()` bọc `try/except` để dọn dẹp socket an toàn ngay cả khi xảy ra `FatalTraCIError` lúc đóng mô phỏng đột ngột.
6. **Liên kết chéo:** [`traci_manager.py`](../src/ftl26/controller/traci_manager.py) · [`test_traci_connection.py`](../tests/test_traci_connection.py) · [`docs/02_system_architecture.md`](02_system_architecture.md)

</details>

</details>

<details>
<summary><strong>Tầng 4: Simulation Runners (Sinh Kịch bản &amp; Điều phối Chạy Mô phỏng)</strong></summary>

<details>
<summary><code>src/ftl26/simulation/scenario_generator.py</code> — CLI Sinh Kịch bản Hợp nhất</summary>

1. **Vai trò & Vị trí trong luồng xử lý:** Hợp nhất 2 script sinh kịch bản rời rạc cũ thành một CLI duy nhất (`--mode adaptive|static|all`) tạo 18 bộ `.rou.xml` và `.sumocfg`.
2. **Logic cốt lõi:** `build_route_xml()` và `build_sumocfg_xml()` sinh nội dung XML với đường dẫn tương đối `../../../../sumo_networks/...` và `../../../../results/logs/...`.
3. **Hợp đồng dữ liệu Đầu vào / Đầu ra:** `generate_scenarios(mode: str) -> List[Path]` nhận `"adaptive"`, `"static"`, hoặc `"all"`.
4. **Tham số cấu hình liên kết:** Đọc `fixed_demand`, `scenarios`, `simulation.scenarios_dir`, `simulation.results_logs_dir` từ `configs/simulation_config.yaml`.
5. **Lý do thiết kế kỹ thuật:** Đảm bảo 100% đồng bộ đường dẫn mỗi khi cấu trúc thư mục hoặc mức lưu lượng thay đổi.
6. **Liên kết chéo:** [`scenario_generator.py`](../src/ftl26/simulation/scenario_generator.py) · [`simulation_config.yaml`](../configs/simulation_config.yaml)

</details>

<details>
<summary><code>src/ftl26/simulation/run_adaptive.py</code> &amp; <code>src/ftl26/simulation/run_baseline.py</code> — Trình chạy Thực nghiệm</summary>

1. **Vai trò & Vị trí trong luồng xử lý:** `run_adaptive.py` chạy vòng lặp đóng TraCI + Mamdani; `run_baseline.py` chạy đối chứng đèn tĩnh 60s qua `subprocess.run(["sumo", ...])`.
2. **Logic cốt lõi:** Trong `run_adaptive.py`, tại mỗi bước `step()`, kiểm tra `current_phase == main_phase_idx and current_phase != prev_phase` (cạnh lên chuyển sang Phase `0`) để gọi `controller.compute(arrival, queue)` và áp dụng `set_phase_duration()`.
3. **Hợp đồng dữ liệu Đầu vào / Đầu ra:** Đọc `data/scenarios/{adaptive,baseline_static}/Scen_i/Scen_i.sumocfg` và xuất `tripinfo_Scen{i}.xml` vào `results/logs/{adaptive,baseline_static}/`.
4. **Tham số cấu hình liên kết:** Hỗ trợ cờ CLI `--gui` (cho `run_adaptive.py`) và `--scenarios 1 2 ...` (cho cả hai).
5. **Lý do thiết kế kỹ thuật:** Chỉ cập nhật thời lượng đèn đúng khoảnh khắc bắt đầu pha xanh chính (`prev_phase` check) để tránh ghi đè liên tục ở mỗi giây gây nhiễu chu kỳ đèn.
6. **Liên kết chéo:** [`run_adaptive.py`](../src/ftl26/simulation/run_adaptive.py) · [`run_baseline.py`](../src/ftl26/simulation/run_baseline.py) · [`docs/02_system_architecture.md`](02_system_architecture.md)

</details>

</details>

<details>
<summary><strong>Tầng 5: Analytics, Visualization &amp; QA (Phân tích KPI, Đồ thị 300 DPI &amp; Kiểm thử)</strong></summary>

<details>
<summary><code>src/ftl26/analysis/metrics_extractor.py</code> &amp; <code>data_analyzer.py</code> — Trích xuất KPI XML</summary>

1. **Vai trò & Vị trí trong luồng xử lý:** Hợp nhất 2 bộ phân tích cũ; `metrics_extractor.py` tổng hợp toàn bộ 18 tệp `tripinfo_Scen*.xml` thành `results/metrics_summary.csv`; `data_analyzer.py` vẽ diễn biến hàng đợi theo thời gian.
2. **Logic cốt lõi / Công thức:**
   $$\text{AvgWait} = \frac{1}{N}\sum_{j=1}^{N} \text{waitingTime}_j, \quad \text{Gain (\%)} = \frac{T_{\text{adaptive}} - T_{\text{static}}}{T_{\text{static}}} \times 100$$
3. **Hợp đồng dữ liệu Đầu vào / Đầu ra:** Xuất `results/metrics_summary.csv` với 9 cột (`scenario_id`, `label`, `flow_L1_veh_per_hour`, `static_throughput`, `adaptive_throughput`, `throughput_gain_pct`, `static_avg_wait_s`, `adaptive_avg_wait_s`, `wait_reduction_pct`).
4. **Tham số cấu hình liên kết:** Đọc `results_logs_dir` và `metrics_summary_csv` từ `configs/simulation_config.yaml`.
5. **Lý do thiết kế kỹ thuật:** Tại Kịch bản 1 (`flow_L1 == 0`), áp dụng quy ước `adaptive_avg_wait_s = 0.0` cho nhánh chính (và ghi chú rõ giá trị XML nền `5.48s` trên 900 xe nhánh phụ trong báo cáo).
6. **Liên kết chéo:** [`metrics_extractor.py`](../src/ftl26/analysis/metrics_extractor.py) · [`data_analyzer.py`](../src/ftl26/analysis/data_analyzer.py) · [`results/metrics_summary.csv`](../results/metrics_summary.csv)

</details>

<details>
<summary><code>src/ftl26/visualization/plot_fuzzy_sets.py</code> &amp; <code>plot_benchmarks.py</code> — Trực quan hóa 300 DPI</summary>

1. **Vai trò & Vị trí trong luồng xử lý:** Sinh toàn bộ đồ thị chất lượng xuất bản (`dpi=300`) phục vụ `README.md` và `docs/`.
2. **Logic cốt lõi:** `plot_fuzzy_sets.py` vẽ 3 biểu đồ `trimf` (`membership_functions.png`) và lưới 33×31 điểm cho mặt điều khiển 3D (`control_surface_3d.png`); `plot_benchmarks.py` đọc `metrics_summary.csv` vẽ biểu đồ cột so sánh.
3. **Hợp đồng dữ liệu Đầu vào / Đầu ra:** Xuất PNG vào `assets/fuzzy_system/` và `assets/benchmarks/`.
4. **Tham số cấu hình liên kết:** Nạp từ `configs/fuzzy_params.yaml` và `configs/simulation_config.yaml`.
5. **Lý do thiết kế kỹ thuật:** Sử dụng trực tiếp `MamdaniTrafficController.compute()` để vẽ mặt 3D, đảm bảo đồ thị phản ánh chính xác 100% hành vi của hệ thống chạy thực tế.
6. **Liên kết chéo:** [`plot_fuzzy_sets.py`](../src/ftl26/visualization/plot_fuzzy_sets.py) · [`plot_benchmarks.py`](../src/ftl26/visualization/plot_benchmarks.py) · [`docs/03_benchmark_report.md`](03_benchmark_report.md)

</details>

<details>
<summary><code>tests/test_fuzzy_engine.py</code> &amp; <code>tests/test_traci_connection.py</code> — Kiểm thử Tự động</summary>

1. **Vai trò & Vị trí trong luồng xử lý:** Đảm bảo tính đúng đắn của lõi suy luận Mamdani và khả năng tích hợp SUMO trên môi trường phát triển/CI.
2. **Logic cốt lõi:** `test_fuzzy_engine.py` gồm `test_no_traci_dependency()`, `test_mamdani_rule_regimes()` (7 điểm kiểm thử từ `(0,0)` đến `(80,45)`), và `test_input_clamping_for_extreme_flows()`; `test_traci_connection.py` kiểm tra `SUMO_HOME` (tự động `pytest.skip` nếu chạy trên CI không cài SUMO).
3. **Hợp đồng dữ liệu Đầu vào / Đầu ra:** Khẳng định đầu ra `float` nằm trong khoảng ngữ nghĩa kỳ vọng (`Short: [5,18]s`, `Medium: [25,35]s`, `Long: [40,55]s`).
4. **Tham số cấu hình liên kết:** Cấu hình `pythonpath = ["src"]` trong `pyproject.toml` và chạy tự động tại `.github/workflows/ci.yml`.
5. **Lý do thiết kế kỹ thuật:** Cho phép kiểm thử hồi quy thuật toán mờ trong `< 3 giây` mà không cần khởi động SUMO.
6. **Liên kết chéo:** [`test_fuzzy_engine.py`](../tests/test_fuzzy_engine.py) · [`test_traci_connection.py`](../tests/test_traci_connection.py) · [`.github/workflows/ci.yml`](../.github/workflows/ci.yml)

</details>

</details>

---

## Phần 4: Bảng Ma trận Thống kê Hiện trạng (Module & QA Inventory Matrix)

| Tầng Kiến trúc | Tệp / Module | Chức năng Chính | Trạng thái Kiểm thử | Mức độ Sẵn sàng |
| :--- | :--- | :--- | :---: | :---: |
| **Config** | [`configs/fuzzy_params.yaml`](../configs/fuzzy_params.yaml) | Tập mờ & 9 luật Mamdani | Xác thực qua `test_fuzzy_engine.py` | Sẵn sàng |
| **Config** | [`configs/simulation_config.yaml`](../configs/simulation_config.yaml) | Topology & 9 kịch bản SUMO | Xác thực qua CLI & XML check | Sẵn sàng |
| **Config** | [`src/ftl26/config.py`](../src/ftl26/config.py) | Nạp YAML độc lập CWD | Phủ gián tiếp qua `pytest` | Sẵn sàng |
| **Controller** | [`src/ftl26/controller/fuzzy_engine.py`](../src/ftl26/controller/fuzzy_engine.py) | Lõi suy luận `MamdaniTrafficController` | `9/9` cases `PASSED` (`pytest`) | Sẵn sàng |
| **Controller** | [`src/ftl26/controller/traci_manager.py`](../src/ftl26/controller/traci_manager.py) | Socket TraCI & điều khiển pha | `1/1` smoke test `PASSED` | Sẵn sàng |
| **Simulation** | [`src/ftl26/simulation/scenario_generator.py`](../src/ftl26/simulation/scenario_generator.py) | Sinh 18 `.sumocfg` / `.rou.xml` | Đã chạy & kiểm tra 18 XML | Sẵn sàng |
| **Simulation** | [`src/ftl26/simulation/run_adaptive.py`](../src/ftl26/simulation/run_adaptive.py) | Chạy vòng kín Mamdani + TraCI | Kiểm chứng trên log 9 kịch bản | Sẵn sàng |
| **Simulation** | [`src/ftl26/simulation/run_baseline.py`](../src/ftl26/simulation/run_baseline.py) | Chạy đối chứng đèn tĩnh 60s | Kiểm chứng trên log 9 kịch bản | Sẵn sàng |
| **Analysis** | [`src/ftl26/analysis/metrics_extractor.py`](../src/ftl26/analysis/metrics_extractor.py) | Xuất `results/metrics_summary.csv` | Đã chạy & khớp 100% XML | Sẵn sàng |
| **Analysis** | [`src/ftl26/analysis/data_analyzer.py`](../src/ftl26/analysis/data_analyzer.py) | Phân tích đơn kịch bản & queue | Đạt chuẩn `flake8` | Sẵn sàng |
| **Visualization** | [`src/ftl26/visualization/plot_fuzzy_sets.py`](../src/ftl26/visualization/plot_fuzzy_sets.py) | Vẽ MF & mặt điều khiển 3D | Đã xuất 2 PNG 300 DPI | Sẵn sàng |
| **Visualization** | [`src/ftl26/visualization/plot_benchmarks.py`](../src/ftl26/visualization/plot_benchmarks.py) | Vẽ biểu đồ đối chứng KPI | Đã xuất 2 PNG 300 DPI | Sẵn sàng |
| **CI/CD** | [`.github/workflows/ci.yml`](../.github/workflows/ci.yml) | Tự động chạy `flake8` & `pytest` | `flake8` (0 lỗi), `pytest` (10/10) | Sẵn sàng |

