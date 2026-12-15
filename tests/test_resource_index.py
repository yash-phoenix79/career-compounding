import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CLI = Path(__file__).resolve().parents[1] / "tools" / "resource_index.py"


class IndexTest(unittest.TestCase):
    def index(self, text, *args):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.md"
            path.write_text(text, encoding="utf8")
            return json.loads(subprocess.check_output(
                [sys.executable, CLI, path, *args], text=True))

    def test_bad_authorities_do_not_discard_good_neighbors(self):
        data = self.index("https://[broken https:///missing https://bad-.test "
                          "https://ok.test:90000 https://ok.test/x")
        self.assertEqual(list(data["records"]), ["https://ok.test/x"])
        self.assertEqual([row["original"] for row in data["unresolved"]],
                         ["https://[broken", "https:///missing", "https://bad-.test",
                          "https://ok.test:90000"])

    def test_delimiters_and_exact_location(self):
        data = self.index("# Shapes\nSee [round](https://docs.test/A_(B(C))) "
                          "and [open](https://docs.test/later")
        url = "https://docs.test/A_(B(C))"
        row, = data["records"][url]
        self.assertEqual((row["line"], row["column"], row["original"]), (2, 13, url))
        bad, = data["unresolved"]
        self.assertEqual(bad["original"], "https://docs.test/later")

    def test_search_preserves_all_original_occurrences(self):
        data = self.index("[Needle](https://EXAMPLE.test/p?utm_medium=one)\n"
                          "[Other](https://example.test/p?UTM_source=two)", "--search", "needle")
        self.assertEqual((data["raw"], data["unique"]), (2, 1))
        self.assertEqual([r["original"] for r in data["records"]["https://example.test/p"]],
                         ["https://EXAMPLE.test/p?utm_medium=one", "https://example.test/p?UTM_source=two"])

    def test_single_dns_root_dot_and_repeated_dots(self):
        data = self.index("https://valid.test./path https://invalid.test../path "
                          "https://neighbor.test/path")
        self.assertEqual(set(data["records"]),
                         {"https://valid.test./path", "https://neighbor.test/path"})
        rejected, = data["unresolved"]
        self.assertEqual(rejected["original"], "https://invalid.test../path")
