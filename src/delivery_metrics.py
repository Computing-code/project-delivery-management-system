"""Calculate simple delivery-health metrics from a CSV export."""
import csv
from datetime import date
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "project_status.csv"

def load_items(path=DATA):
    with open(path, newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))

def summarize(items, today=None):
    today = today or date.today()
    total = len(items)
    completed = sum(row["status"].lower() == "done" for row in items)
    overdue = sum(
        row["status"].lower() != "done"
        and date.fromisoformat(row["due_date"]) < today
        for row in items
    )
    at_risk = sum(row["milestone_health"].lower() == "at-risk" for row in items)
    return {
        "total": total,
        "completed": completed,
        "completion_rate": round(completed / total * 100, 1) if total else 0.0,
        "overdue_open": overdue,
        "at_risk_milestones": at_risk,
    }

def main():
    metrics = summarize(load_items())
    print("DELIVERY HEALTH")
    for key, value in metrics.items():
        print(f"{key.replace('_', ' ').title()}: {value}")

if __name__ == "__main__":
    main()
