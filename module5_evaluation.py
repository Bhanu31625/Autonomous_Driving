"""Module 5: Save risk, confidence and virtual-control results to CSV."""

import csv
import os
from datetime import datetime
import config


class ProjectEvaluator:
    def __init__(self):
        self.rows = []
        self.risk_counts = {"LOW": 0, "MEDIUM": 0, "HIGH": 0}

    def record(self, decision, control):
        self.risk_counts[decision["risk"]] += 1

        self.rows.append({
            "time": datetime.now().isoformat(timespec="seconds"),
            "risk": decision["risk"],
            "confidence": (
                "" if decision["confidence"] is None
                else round(decision["confidence"], 3)
            ),
            "target_speed_kmh": control["target_speed"],
            "virtual_speed_kmh": control["current_speed"],
            "throttle": control["throttle"],
            "brake": control["brake"],
            "steering": control["steering"],
            "status": control["status"],
            "reason": decision["reason"]
        })

    def save(self):
        folder = os.path.dirname(config.CSV_OUTPUT)
        if folder:
            os.makedirs(folder, exist_ok=True)

        fields = [
            "time", "risk", "confidence", "target_speed_kmh",
            "virtual_speed_kmh", "throttle", "brake", "steering",
            "status", "reason"
        ]

        with open(config.CSV_OUTPUT, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(self.rows)

        print(f"[Module 5] Saved results to {config.CSV_OUTPUT}")
        print("[Module 5] Risk summary:", self.risk_counts)
        print("[Module 5] Frames evaluated:", len(self.rows))
