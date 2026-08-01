import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from task_tracker.models import Task, VALID_STATUSES  # noqa: E402


class TestTaskModel(unittest.TestCase):
    def test_default_status_is_todo(self):
        task = Task(title="hello")
        self.assertEqual(task.status, "todo")
        self.assertTrue(task.id)

    def test_empty_title_rejected(self):
        with self.assertRaises(ValueError):
            Task(title="   ")

    def test_invalid_status_rejected(self):
        with self.assertRaises(ValueError):
            Task(title="x", status="nope")

    def test_round_trip_dict(self):
        task = Task(title="test")
        restored = Task.from_dict(task.to_dict())
        self.assertEqual(restored, task)

    def test_all_statuses_valid(self):
        for status in VALID_STATUSES:
            task = Task(title="x", status=status)
            self.assertEqual(task.status, status)


if __name__ == "__main__":
    unittest.main()
