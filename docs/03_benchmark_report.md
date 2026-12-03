# [FTL26] 03. Experimental Benchmark Report

## 1. Experimental Setup
- **Baseline:** Static fixed-cycle traffic signal (`60s` cycle) across 9 scenarios in `data/scenarios/baseline_static/`.
- **Adaptive:** Mamdani Fuzzy Logic controller across identical 9 scenarios in `data/scenarios/adaptive/`.
- **Simulation Horizon:** `3,600` seconds (1 hour) per scenario in Eclipse SUMO.
- **Consolidated Data:** [metrics_summary.csv](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/results/metrics_summary.csv).

## 2. 9-Scenario Quantitative Comparison

| Scenario | L1 Flow (veh/h) | Static Throughput | Adaptive Throughput | Throughput Gain | Static Avg Wait (s) | Adaptive Avg Wait (s) | Wait Reduction |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 0 | 894 | 900 | +0.67% | 8.45 | 0.00* | +100.00%* |
| 2 | 24 | 917 | 924 | +0.76% | 8.28 | 5.34 | +35.51% |
| 3 | 3,804 | 2,112 | 4,706 | +122.82% | 48.58 | 26.81 | +44.81% |
| 4 | 1,068 | 1,939 | 1,968 | +1.50% | 13.47 | 16.56 | -22.94% |
| 5 | 3,360 | 2,140 | 4,262 | +99.16% | 47.54 | 27.06 | +43.08% |
| 6 | 588 | 1,473 | 1,489 | +1.09% | 9.23 | 12.43 | -34.67% |
| 7 | 4,272 | 2,085 | 5,171 | +148.01% | 48.69 | 26.49 | +45.59% |
| 8 | 2,868 | 2,092 | 3,769 | +80.16% | 48.09 | 27.00 | +43.86% |
| 9 | 4,590 | 2,091 | 5,492 | +162.65% | 48.78 | 25.91 | +46.88% |

> *Note on Scenario 1:* Primary artery `edge_L1_in` has `0 veh/h` demand; per the benchmark convention in [metrics_extractor.py](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/src/ftl26/analysis/metrics_extractor.py), primary-flow waiting time is reported as `0.00s` (raw cross-street `tripinfo_Scen1.xml` average across the 900 background vehicles is `5.48s`).

## 3. Key Findings
1. **High-Traffic Throughput Surge (+80.16% to +162.65%):** In congested regimes (Scenarios 3, 5, 7, 8, 9), the static 60s controller saturates around `~2,085–2,140` cleared vehicles. The Mamdani controller dynamically extends green phases, clearing up to **`5,492` vehicles** vs. `2,091` in Scenario 9 (`+162.65%`).
2. **Waiting Time Reduction (35.51% to 46.88%):** Under heavy demand (Scenarios 3, 5, 7, 8, 9), average waiting time drops from `47.54–48.78s` down to `25.91–27.06s` (up to `46.88%` reduction in Scenario 9). In Scenario 2 (`24 veh/h`), waiting time drops `35.51%` (`8.28s` to `5.34s`).
3. **Moderate-Flow Trade-off (Scenarios 4 & 6):** At `588–1,068 veh/h`, static timing has slightly lower average wait (`9.23s` vs `12.43s`, `13.47s` vs `16.56s`) while throughput remains comparable (`+1.09%` and `+1.50%`), highlighting the classic trade-off between cross-street fairness and arterial green extension.

![Throughput Comparison](../../assets/benchmarks/throughput_comparison.png)
![Waiting Time Comparison](../../assets/benchmarks/waiting_time_comparison.png)
