import unittest

from katas.percentile import percentile

TIMES = [12, 15, 11, 90, 14, 13, 16, 12, 18, 250]


class TestPercentile(unittest.TestCase):
    def test_examples_from_docstring(self):
        self.assertEqual(percentile(TIMES, 50), 14)
        self.assertEqual(percentile(TIMES, 90), 90)
        self.assertEqual(percentile(TIMES, 95), 250)

    def test_p100_is_the_maximum(self):
        self.assertEqual(percentile(TIMES, 100), 250)

    def test_tiny_percentile_is_the_minimum(self):
        self.assertEqual(percentile(TIMES, 1), 11)

    def test_single_value(self):
        self.assertEqual(percentile([7], 95), 7)

    def test_rank_is_rounded_up(self):
        # 4 values, p=60 -> rank ceil(2.4) = 3
        self.assertEqual(percentile([10, 20, 30, 40], 60), 30)

    def test_exact_rank_is_not_rounded_further(self):
        # 4 values, p=50 -> rank 2
        self.assertEqual(percentile([10, 20, 30, 40], 50), 20)

    def test_unsorted_input(self):
        self.assertEqual(percentile([5, 1, 4, 2, 3], 80), 4)

    def test_does_not_modify_the_input(self):
        values = [3, 1, 2]
        percentile(values, 50)
        self.assertEqual(values, [3, 1, 2])

    def test_works_with_floats(self):
        self.assertEqual(percentile([0.5, 1.5, 2.5, 3.5], 75), 2.5)

    def test_hundred_requests_p95(self):
        values = list(range(1, 101))
        self.assertEqual(percentile(values, 95), 95)

    def test_empty_list_raises(self):
        with self.assertRaises(ValueError):
            percentile([], 95)

    def test_invalid_percentile_raises(self):
        for p in (0, -5, 100.1, 150):
            with self.subTest(p=p), self.assertRaises(ValueError):
                percentile([1, 2, 3], p)


if __name__ == '__main__':
    unittest.main()
