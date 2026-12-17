import unittest

from rekenen import tel_op


class TestRekenen(unittest.TestCase):
    def test_tel_op(self):
        self.assertEqual(tel_op(2, 3), 5)

if __name__ == "__main__":
    unittest.main()