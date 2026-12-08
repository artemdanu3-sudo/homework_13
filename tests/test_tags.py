import unittest

from tags import normalize_tag


class TestNormalizeTag(unittest.TestCase):
    def test_trims_outer_spaces(self):
        self.assertEqual(normalize_tag("  python  "), "python")

    def test_keeps_inner_spaces(self):
        self.assertEqual(normalize_tag("  data  science "), "data  science")


if __name__ == "__main__":
    unittest.main()
