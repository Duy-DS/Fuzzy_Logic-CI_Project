# [FTL26] 01. Mamdani Fuzzy Logic Controller Design

## 1. Overview
The `[FTL26]` adaptive traffic signal controller replaces fixed-cycle 60-second green phases with a **two-input, single-output Mamdani Fuzzy Inference System (FIS)** implemented via `scikit-fuzzy` in [fuzzy_engine.py](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/src/ftl26/controller/fuzzy_engine.py) and parameterized in [fuzzy_params.yaml](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/configs/fuzzy_params.yaml).

## 2. Linguistic Variables & Membership Functions
All variables use triangular membership functions (`trimf`) over discrete universes of discourse:

| Variable | Role | Universe | Term | Label | Vertices `[a, b, c]` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `arrival` | Input (Primary `edge_L1_in`) | `[0, 80]` (step `1`) | `F` | Few | `[0, 0, 40]` |
| `arrival` | Input (Primary `edge_L1_in`) | `[0, 80]` (step `1`) | `MY` | Medium | `[20, 40, 60]` |
| `arrival` | Input (Primary `edge_L1_in`) | `[0, 80]` (step `1`) | `TMY` | Too Many | `[40, 80, 80]` |
| `queue` | Input (Cross `edge_L3_in + edge_L4_in`) | `[0, 45]` (step `0.5`) | `S` | Short | `[0, 0, 22.5]` |
| `queue` | Input (Cross `edge_L3_in + edge_L4_in`) | `[0, 45]` (step `0.5`) | `M` | Medium | `[10, 22.5, 35]` |
| `queue` | Input (Cross `edge_L3_in + edge_L4_in`) | `[0, 45]` (step `0.5`) | `L` | Long | `[22.5, 45, 45]` |
| `green_duration` | Output (Phase 0 Green) | `[0, 60]` (step `1`) | `S` | Short | `[0, 0, 30]` |
| `green_duration` | Output (Phase 0 Green) | `[0, 60]` (step `1`) | `M` | Medium | `[15, 30, 45]` |
| `green_duration` | Output (Phase 0 Green) | `[0, 60]` (step `1`) | `L` | Long | `[30, 60, 60]` |

![Membership Functions](../../assets/fuzzy_system/membership_functions.png)

## 3. Mamdani 3x3 Rule Matrix
The rule base balances primary artery throughput against cross-street starvation:

| Arrival \ Queue | `S` (Short) | `M` (Medium) | `L` (Long) |
| :--- | :---: | :---: | :---: |
| **`F` (Few)** | `S` | `S` | `S` |
| **`MY` (Medium)** | `M` | `M` | `S` |
| **`TMY` (Too Many)** | `L` | `L` | `M` |

- **Inference:** Mamdani min-max composition (`&` AND operator).
- **Defuzzification:** Centroid method (`centroid`), outputting green duration rounded to 0.1s.
- **Safety Clamping:** Inputs exceeding `[0, 80]` (arrival) or `[0, 45]` (queue) are clamped before fuzzification.

![3D Control Surface](../../assets/fuzzy_system/control_surface_3d.png)
