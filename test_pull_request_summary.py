import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pull_request_summary as m
class T(unittest.TestCase):
    def test_plan(self):
        diff = "+++ b/app.py\n+x = 1\n+++ b/test_app.py\n+assert True\n"
        got = m.summary(diff)
        self.assertIn("Run python test_app.py", got["test_plan"])
        self.assertIn("2 file", got["summary"])
    def test_no_files(self):
        with self.assertRaises(ValueError):
            m.summary("+just a line\n")
    def test_default_plan(self):
        self.assertEqual(m.summary("+++ b/app.py\n+x = 1\n")["test_plan"], ["Run the existing test suite."])
