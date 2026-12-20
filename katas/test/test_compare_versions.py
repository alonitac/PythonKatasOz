import unittest

from katas.compare_versions import compare_versions


class TestCompareVersions(unittest.TestCase):
    def test_equal(self):
        self.assertEqual(compare_versions("1.2.3", "1.2.3"), 0)

    def test_older_and_newer(self):
        self.assertEqual(compare_versions("1.2.0", "1.10.0"), -1)
        self.assertEqual(compare_versions("1.10.0", "1.2.0"), 1)

    def test_compared_as_numbers_not_text(self):
        self.assertEqual(compare_versions("1.9", "1.10"), -1)
        self.assertEqual(compare_versions("10.0", "9.9"), 1)

    def test_missing_parts_are_zero(self):
        self.assertEqual(compare_versions("2.0", "2.0.0"), 0)
        self.assertEqual(compare_versions("1", "1.0.0.0"), 0)

    def test_longer_version_with_non_zero_tail_is_newer(self):
        self.assertEqual(compare_versions("0.9.1", "0.9"), 1)
        self.assertEqual(compare_versions("0.9", "0.9.1"), -1)

    def test_leading_zeros_are_ignored(self):
        self.assertEqual(compare_versions("1.01", "1.001"), 0)
        self.assertEqual(compare_versions("1.01", "1.1"), 0)
        self.assertEqual(compare_versions("1.02", "1.1"), 1)

    def test_first_difference_decides(self):
        self.assertEqual(compare_versions("1.0.9", "1.1.0"), -1)
        self.assertEqual(compare_versions("2.0.0", "1.99.99"), 1)

    def test_single_numbers(self):
        self.assertEqual(compare_versions("3", "12"), -1)
        self.assertEqual(compare_versions("0", "0"), 0)

    def test_zero_prefix(self):
        self.assertEqual(compare_versions("0.0.1", "0.0.0"), 1)
        self.assertEqual(compare_versions("0.0", "0"), 0)


if __name__ == '__main__':
    unittest.main()
