import unittest
import src.myFunction as functions

class SumTest(unittest.TestCase):
    def test_Sum(self):
        self.assertEqual(functions.Sum(1, 1), 2)
        self.assertTrue(functions.Sum(1, 2) == 3)