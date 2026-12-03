# [FTL26] Adaptive Traffic Signal Control System via Mamdani Fuzzy Logic & SUMO

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB.svg)](https://www.python.org/downloads/)
[![Eclipse SUMO](https://img.shields.io/badge/SUMO-TraCI-orange.svg)](https://eclipse.dev/sumo/)
[![scikit-fuzzy](https://img.shields.io/badge/scikit--fuzzy-Mamdani%20FIS-2ecc71.svg)](https://pythonhosted.org/scikit-fuzzy/)
[![CI](https://img.shields.io/badge/CI-pytest%20%26%20flake8-blue.svg)](.github/workflows/ci.yml)

**`[FTL26]`** is a modular, production-structured research codebase for real-time adaptive traffic signal control at an isolated 4-way intersection (`clusterJ5_J7_J8`) using a **Mamdani Fuzzy Inference System (FIS)** coupled with **Eclipse SUMO** via **TraCI**.

---

## Key Benchmark Highlights (9 Scenarios: 0 – 4,590 veh/h)

Evaluated across 9 one-hour (`3,600s`) mixed-traffic simulations (70% cars, 20% motorcycles, 10% buses + pedestrian crossings) against a **60s fixed-cycle static baseline**:

- **Throughput Gain (+80.16% to +162.65% in High-Traffic Regimes):** In peak congestion (Scenario 9, `4,590 veh/h` on `edge_L1_in`), the Mamdani controller clears **`5,492` vehicles** compared to **`2,091` vehicles** under static 60s control (`+162.65%`).
- **Waiting Time Reduction (35.51% to 46.88%):** Average waiting time drops from `48.78s` to `25.91s` in Scenario 9 (`-46.88%`), and from `8.45s` to `0.00s` in Scenario 1 (zero primary-artery demand).
- **Zero-SUMO Unit Testing:** Pure `scikit-fuzzy` inference engine ([fuzzy_engine.py](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/src/ftl26/controller/fuzzy_engine.py)) is fully decoupled from TraCI ([traci_manager.py](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/src/ftl26/controller/traci_manager.py)) and parameterized via YAML ([configs/](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/configs/fuzzy_params.yaml)).

| Throughput Comparison | Waiting Time Comparison |
| :---: | :---: |
| ![Throughput](assets/benchmarks/throughput_comparison.png) | ![Waiting Time](assets/benchmarks/waiting_time_comparison.png) |

---

## Repository Architecture

```text
Fuzzy_Logic-CI_Project/
├── .github/workflows/ci.yml         # Automated flake8 + pytest CI
├── assets/                          # 300 DPI architecture, fuzzy, and benchmark visuals
├── configs/                         # Centralized YAML parameters (fuzzy_params.yaml, simulation_config.yaml)
├── data/
│   ├── raw/                         # Camera traffic flow dataset (0 - 4,590 veh/h)
│   └── scenarios/                   # 9 adaptive & 9 baseline_static SUMO scenarios
├── docs/                            # Technical & academic documentation + 8 reference PDFs
├── results/                         # SUMO tripinfo XML logs & consolidated metrics_summary.csv
├── src/ftl26/                       # Installable Python package (controller, simulation, analysis, visualization)
├── sumo_networks/                   # cross.net.xml, addition.add.xml, and archive/
├── tests/                           # Unit & integration tests (pytest)
├── pyproject.toml
└── requirements.txt
```

---

## Quickstart

### 1. Environment Setup
```bash
pip install -r requirements.txt
pip install -e .
```
Ensure **Eclipse SUMO** is installed and `SUMO_HOME` is set when running live simulations.

### 2. Run Unit Tests (No SUMO Required)
```bash
pytest tests/test_fuzzy_engine.py -v
```

### 3. Generate Scenarios, Run Simulations & Extract Benchmarks
```bash
# 1. Generate/sync all 18 .rou.xml and .sumocfg files
python -m ftl26.simulation.scenario_generator --mode all

# 2. Run baseline static (60s) & adaptive Mamdani simulations
python -m ftl26.simulation.run_baseline
python -m ftl26.simulation.run_adaptive

# 3. Extract metrics_summary.csv & regenerate 300 DPI plots
python -m ftl26.analysis.metrics_extractor --mode both
python -m ftl26.visualization.plot_fuzzy_sets
python -m ftl26.visualization.plot_benchmarks
```

---

## Documentation
- [01. Mamdani Fuzzy Logic Design](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/docs/01_fuzzy_logic_design.md)
- [02. System Architecture & TraCI Pipeline](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/docs/02_system_architecture.md)
- [03. Experimental Benchmark Report](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/docs/03_benchmark_report.md)
- [Consolidated Benchmark CSV](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/results/metrics_summary.csv)

## Authors
`Duy-DS` · `nguyenthanhdat180905-cloud` · `TonOfWeight072501` · `nguyen-cong-tri` · `CHIVY2005`
