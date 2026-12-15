import sys
import unittest
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from delivery_metrics import summarize

class DeliveryMetricsTests(unittest.TestCase):
    def test_metrics(self):
        rows = [
            {"status":"done","due_date":"2026-12-01","milestone_health":"green"},
            {"status":"in-progress","due_date":"2026-12-09","milestone_health":"at-risk"},
        ]
        result = summarize(rows, today=date(2026, 12, 10))
        self.assertEqual(result["total"], 2)
        self.assertEqual(result["completed"], 1)
        self.assertEqual(result["completion_rate"], 50.0)
        self.assertEqual(result["overdue_open"], 1)
        self.assertEqual(result["at_risk_milestones"], 1)

    def test_empty_input(self):
        self.assertEqual(summarize([], today=date(2026, 12, 10))["completion_rate"], 0.0)

if __name__ == "__main__":
    unittest.main()
