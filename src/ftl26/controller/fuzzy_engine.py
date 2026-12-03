"""Pure Scikit-Fuzzy Mamdani inference engine for adaptive traffic signal control."""

from pathlib import Path
from typing import Optional
import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

from ftl26.config import load_yaml_config


class MamdaniTrafficController:
    """Mamdani fuzzy logic controller mapping (arrival, queue) to green phase duration."""

    def __init__(self, config_path: Optional[Path] = None) -> None:
        cfg = load_yaml_config("configs/fuzzy_params.yaml", config_path=config_path)
        variables = cfg["variables"]

        arr_cfg = variables["arrival"]
        que_cfg = variables["queue"]
        grn_cfg = variables["green_duration"]

        self.arrival_min = float(arr_cfg["min"])
        self.arrival_max = float(arr_cfg["max"])
        self.queue_min = float(que_cfg["min"])
        self.queue_max = float(que_cfg["max"])

        self.arrival = ctrl.Antecedent(
            np.arange(arr_cfg["min"], arr_cfg["max"] + arr_cfg["step"], arr_cfg["step"]),
            "arrival",
        )
        self.queue = ctrl.Antecedent(
            np.arange(que_cfg["min"], que_cfg["max"] + que_cfg["step"], que_cfg["step"]),
            "queue",
        )
        self.green_duration = ctrl.Consequent(
            np.arange(grn_cfg["min"], grn_cfg["max"] + grn_cfg["step"], grn_cfg["step"]),
            "green_duration",
            defuzzify_method=cfg.get("defuzzification", "centroid"),
        )

        for term, mf in arr_cfg["membership_functions"].items():
            self.arrival[term] = fuzz.trimf(self.arrival.universe, mf["vertices"])

        for term, mf in que_cfg["membership_functions"].items():
            self.queue[term] = fuzz.trimf(self.queue.universe, mf["vertices"])

        for term, mf in grn_cfg["membership_functions"].items():
            self.green_duration[term] = fuzz.trimf(self.green_duration.universe, mf["vertices"])

        rules = [
            ctrl.Rule(
                self.arrival[rule["arrival"]] & self.queue[rule["queue"]],
                self.green_duration[rule["output"]],
            )
            for rule in cfg["rules"]
        ]

        self.traffic_ctrl = ctrl.ControlSystem(rules)
        self.traffic_sim = ctrl.ControlSystemSimulation(self.traffic_ctrl)

    def compute(self, current_arrival: float, current_queue: float) -> float:
        """Compute optimal green phase duration (seconds) for given arrival and queue counts."""
        clamped_arrival = float(np.clip(current_arrival, self.arrival_min, self.arrival_max))
        clamped_queue = float(np.clip(current_queue, self.queue_min, self.queue_max))

        self.traffic_sim.input["arrival"] = clamped_arrival
        self.traffic_sim.input["queue"] = clamped_queue
        self.traffic_sim.compute()

        return round(float(self.traffic_sim.output["green_duration"]), 1)


TrafficFuzzyController = MamdaniTrafficController
