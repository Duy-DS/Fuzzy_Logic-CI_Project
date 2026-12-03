# [FTL26] 02. System Architecture & TraCI Pipeline

## 1. Architectural Separation of Concerns
The refactored `[FTL26]` codebase decouples pure fuzzy inference from SUMO simulation I/O and configuration:

```mermaid
flowchart LR
    CFG["configs/*.yaml"] --> FE["MamdaniTrafficController\n(fuzzy_engine.py)"]
    CFG --> TM["TraCIManager\n(traci_manager.py)"]
    SUMO["SUMO Network\n(cross.net.xml, tls: clusterJ5_J7_J8)"] <-->|"TraCI Socket\n(edge_L1_in, edge_L3_in, edge_L4_in)"| TM
    TM -->|"arrival, queue"| FE
    FE -->|"green_duration (s)"| TM
    SUMO -->|"tripinfo_Scen*.xml\nqueue_Scen*.xml"| EXT["metrics_extractor.py"]
    EXT --> CSV["results/metrics_summary.csv"]
    CSV --> VIZ["plot_benchmarks.py"]
```

![SUMO TraCI Pipeline](../../assets/architecture/sumo_traci_pipeline.png)

## 2. SUMO Intersection Topology
- **Network File:** [cross.net.xml](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/sumo_networks/cross.net.xml)
- **Additional Elements:** [addition.add.xml](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/sumo_networks/addition.add.xml)
- **Traffic Light Controller ID:** `clusterJ5_J7_J8`
- **Monitored Approaches:**
  - Primary Arrival Edge: `edge_L1_in` (variable demand `0` to `4,590 veh/h`)
  - Cross-Street Queue Edges: `edge_L3_in` (`400 veh/h`) and `edge_L4_in` (`300 veh/h`)
  - Secondary Opposite Edge: `edge_L2_in` (`200 veh/h`)
  - Pedestrian Crossings: `50 ped/h` (`L1->L2`) and `40 ped/h` (`L3->L4`)
- **Mixed Traffic Composition:** 70% passenger cars, 20% motorcycles, 10% buses.

## 3. Control Loop Execution
In [run_adaptive.py](file:///f:/Study%20Materials/specialized_subject/Computational%20Intelligence%20(CI)/CI_Final_PJ/src/ftl26/simulation/run_adaptive.py):
1. `TraCIManager.start()` launches `sumo` (or `sumo-gui` with `--gui`) on the scenario `.sumocfg`.
2. At each simulation step (`0` to `3600` seconds), `TraCIManager.get_current_phase()` monitors `clusterJ5_J7_J8`.
3. On transition into phase `0` (`current_phase == 0 and current_phase != prev_phase`), `TraCIManager.get_arrival_and_queue()` reads `edge_L1_in` vehicle count and `edge_L3_in + edge_L4_in` halting vehicle counts.
4. `MamdaniTrafficController.compute(arrival, queue)` returns the centroid-defuzzified green duration, applied via `traci.trafficlight.setPhaseDuration()`.
