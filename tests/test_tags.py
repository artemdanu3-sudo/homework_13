import unittest

from tags import normalize_tag


class TestNormalizeTag(unittest.TestCase):
    def test_trims_outer_spaces(self):
        self.assertEqual(normalize_tag("  python  "), "python")

    def test_keeps_inner_spaces(self):
        self.assertEqual(normalize_tag("  data  science "), "data  science")

    def test_lowercases_tag(self):
        self.assertEqual(normalize_tag("  Python  "), "python")

    def test_empty_after_strip_raises(self):
        with self.assertRaises(ValueError):
            normalize_tag("    ")


if __name__ == "__main__":
    unittest.main()
