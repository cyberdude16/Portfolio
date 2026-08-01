import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from task_tracker.store import TaskStore  # noqa: E402


class TestTaskStore(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.tmpdir.name, "tasks.json")
        self.store = TaskStore(self.path)

    def tearDown(self):
        self.tmpdir.cleanup()

    def test_file_created_on_init(self):
        self.assertTrue(os.path.exists(self.path))

    def test_add_and_get(self):
        task = self.store.add("buy milk")
        got = self.store.get(task.id)
        self.assertEqual(got.title, "buy milk")

    def test_get_missing_returns_none(self):
        self.assertIsNone(self.store.get("does-not-exist"))

    def test_list_filter(self):
        t1 = self.store.add("a")
        self.store.set_status(t1.id, "done")
        self.store.add("b")
        self.assertEqual([t.id for t in self.store.list("done")], [t1.id])
        self.assertEqual(len(self.store.list()), 2)

    def test_set_status_invalid_raises(self):
        with self.assertRaises(ValueError):
            self.store.set_status("x", "bogus")

    def test_remove(self):
        task = self.store.add("temp")
        self.assertTrue(self.store.remove(task.id))
        self.assertIsNone(self.store.get(task.id))
        self.assertFalse(self.store.remove(task.id))

    def test_persistence_across_instances(self):
        task = self.store.add("persist me")
        reopened = TaskStore(self.path)
        self.assertEqual(reopened.get(task.id).title, "persist me")


if __name__ == "__main__":
    unittest.main()
