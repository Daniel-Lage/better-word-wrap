import unittest
from . import better_word_wrap


class TestSyllableSplit(unittest.TestCase):
    def test_splitting(self):
        actual = len(better_word_wrap("teste", 3))
        expected = 2
        self.assertEqual(
            actual,
            expected,
            msg=f"{"teste"}: expected {expected}, got {actual}",
        )

    def test_hifen(self):
        result = better_word_wrap("teste", 3)
        self.assertEndsWith(
            result[0],
            "-",
            msg=f"{"teste"}: expected tes-, got {result[0]}",
        )


if __name__ == "__main__":
    unittest.main()
