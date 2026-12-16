import subprocess
import sys
import unittest
from pathlib import Path


class AppTest(unittest.TestCase):
    def test_app_prints_greeting(self):
        app_path = Path(__file__).with_name("app.py")
        result = subprocess.run(
            [sys.executable, str(app_path)],
            capture_output=True,
            text=True,
            check=True,
        )

        self.assertEqual(result.stdout, "Hello, World!\n")


if __name__ == "__main__":
    unittest.main()
