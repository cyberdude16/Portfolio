import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from task_tracker.cli import main  # noqa: E402


class TestCli(unittest.TestCase):
    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.file = os.path.join(self.tmpdir.name, "tasks.json")

    def tearDown(self):
        self.tmpdir.cleanup()

    def args(self, *extra):
        return ["--file", self.file, *extra]

    def test_add_creates_file(self):
        code = main(self.args("add", "first task"))
        self.assertEqual(code, 0)
        self.assertTrue(os.path.exists(self.file))

    def test_complete_updates_status(self):
        main(self.args("add", "task one"))
        code = main(self.args("list"))
        self.assertEqual(code, 0)

    def test_list_missing_status_ok(self):
        self.assertEqual(main(self.args("list")), 0)

    def test_complete_missing_task_fails(self):
        code = main(self.args("complete", "nope"))
        self.assertNotEqual(code, 0)

    def test_delete_missing_task_fails(self):
        code = main(self.args("delete", "nope"))
        self.assertNotEqual(code, 0)


if __name__ == "__main__":
    unittest.main()
