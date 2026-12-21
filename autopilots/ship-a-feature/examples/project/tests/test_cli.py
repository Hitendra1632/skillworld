import io
import json
import os
import tempfile
import unittest

from taskbox.cli import main

TASKS = [
    {"id": 1, "title": "write spec", "done": True},
    {"id": 2, "title": "ship it", "done": False},
]


def write_tasks(tasks):
    fd, path = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(tasks, f)
    return path


class TextOutputTests(unittest.TestCase):
    def test_list_prints_one_line_per_task(self):
        path = write_tasks(TASKS)
        out = io.StringIO()
        self.assertEqual(main(["list", "--file", path], out=out), 0)
        self.assertEqual(out.getvalue(), "[x] 1 write spec\n[ ] 2 ship it\n")


class JsonOutputTests(unittest.TestCase):
    def run_json(self, tasks):
        path = write_tasks(tasks)
        out = io.StringIO()
        code = main(["list", "--file", path, "--json"], out=out)
        return code, out.getvalue()

    def test_json_matches_input_tasks(self):
        code, text = self.run_json(TASKS)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(text), TASKS)
        self.assertTrue(text.endswith("\n"))

    def test_json_done_is_boolean(self):
        _, text = self.run_json(TASKS)
        self.assertIs(json.loads(text)[0]["done"], True)

    def test_json_empty_list(self):
        _, text = self.run_json([])
        self.assertEqual(text, "[]\n")

    def test_json_keeps_non_ascii(self):
        _, text = self.run_json([{"id": 1, "title": "caf\u00e9", "done": False}])
        self.assertIn("caf\u00e9", text)
        self.assertNotIn("\\u00e9", text)

    def test_help_mentions_json(self):
        out = io.StringIO()
        import contextlib
        with contextlib.redirect_stdout(out), self.assertRaises(SystemExit):
            main(["--help"])
        self.assertIn("--json", out.getvalue())

    def test_text_output_unchanged_without_flag(self):
        path = write_tasks(TASKS)
        out = io.StringIO()
        main(["list", "--file", path], out=out)
        self.assertEqual(out.getvalue(), "[x] 1 write spec\n[ ] 2 ship it\n")


if __name__ == "__main__":
    unittest.main()
