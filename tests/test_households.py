import unittest

from forecast import households


class HouseholdsTests(unittest.TestCase):
    def test_households(self):
        self.assertEqual(households(3500, 3.5), 1000)

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            households(3500, 0)
