from dataclasses import dataclass
import json

@dataclass
class Process:
    name: str
    monthly_volume: int
    minutes_per_case: float
    error_rate: float        # 0 to 1
    automatability: float    # 0 to 1
    complexity: int          # 1 simple to 5 complex

    def validate(self):
        if self.monthly_volume < 0 or self.minutes_per_case < 0:
            raise ValueError("volume and minutes cannot be negative")
        if not (0 <= self.error_rate <= 1 and 0 <= self.automatability <= 1):
            raise ValueError("rates must be 0 to 1")
        if not 1 <= self.complexity <= 5:
            raise ValueError("complexity must be 1 to 5")

def annual_hours(process):
    process.validate()
    return round(process.monthly_volume * 12 * process.minutes_per_case / 60, 1)

def hours_saved(process):
    """Only the automatable share counts; complexity discounts delivery confidence."""
    confidence = 1 - 0.08 * (process.complexity - 1)
    return round(annual_hours(process) * process.automatability * confidence, 1)

def recommendation(process):
    saved = hours_saved(process)
    if saved >= 500 and process.complexity <= 3:
        return "automate_now"
    if saved >= 150:
        return "pilot_and_measure"
    return "keep_manual_or_simplify_first"

def assess(processes):
    return sorted(({"process": p.name, "annual_hours": annual_hours(p),
                    "hours_saved": hours_saved(p), "recommendation": recommendation(p)}
                   for p in processes), key=lambda r: -r["hours_saved"])

if __name__ == "__main__":
    demo = [Process("Invoice matching", 4000, 6, 0.04, 0.85, 2),
            Process("Warranty claim triage", 2500, 9, 0.06, 0.6, 3),
            Process("Executive report commentary", 40, 120, 0.01, 0.3, 4)]
    print(json.dumps(assess(demo), indent=2))
