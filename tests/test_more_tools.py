import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from budget_tracker import add_expense, summarize
from file_organizer import plan
from job_tracker import add_application, list_applications
from pomodoro import schedule
from unit_converter import convert


class TestMoreTools(unittest.TestCase):
    def test_budget_summary(self):
        with tempfile.TemporaryDirectory() as d:
            db = Path(d) / "expenses.csv"
            add_expense(db, "2026-12-21", "food", 10.50)
            add_expense(db, "2026-12-21", "food", 4.50)
            add_expense(db, "2026-12-21", "bus", 2.00)
            self.assertEqual(summarize(db), {"food": 15.0, "bus": 2.0})

    def test_job_tracker(self):
        with tempfile.TemporaryDirectory() as d:
            db = Path(d) / "applications.csv"
            add_application(db, "Example Co", "Helper", "2026-12-21")
            add_application(db, "Sample LLC", "Clerk", "2026-12-21", "interview")
            self.assertEqual(len(list_applications(db)), 2)
            self.assertEqual(len(list_applications(db, "interview")), 1)

    def test_conversions(self):
        self.assertAlmostEqual(convert("mi_to_km", 1), 1.609344)
        self.assertAlmostEqual(convert("f_to_c", 32), 0)
        self.assertAlmostEqual(convert("c_to_f", 100), 212)

    def test_file_organizer_plan_is_dry(self):
        with tempfile.TemporaryDirectory() as d:
            folder = Path(d)
            (folder / "photo.jpg").write_text("x")
            (folder / "notes.txt").write_text("x")
            moves = {src.name: dst.parent.name for src, dst in plan(folder)}
            self.assertEqual(moves, {"photo.jpg": "images", "notes.txt": "documents"})
            self.assertTrue((folder / "photo.jpg").exists())  # nothing moved

    def test_pomodoro_schedule(self):
        self.assertEqual(schedule(2), [("work", 25), ("break", 5), ("work", 25)])


if __name__ == "__main__":
    unittest.main()
