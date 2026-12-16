import time
import unittest


class SpookyTest(unittest.TestCase):
    def test_something_spooky_after_delay(self):
        time.sleep(60)
        print("something spooky")


if __name__ == "__main__":
    unittest.main()
