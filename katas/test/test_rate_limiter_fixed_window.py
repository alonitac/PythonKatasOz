import unittest
from unittest import mock

from katas.rate_limiter_fixed_window import FixedWindowRateLimiter


class TestFixedWindowRateLimiter(unittest.TestCase):
    def setUp(self):
        self.now = 1000.0                  # a multiple of 10, 5, 2, 1 ...
        patcher = mock.patch("time.time", side_effect=lambda: self.now)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_allows_up_to_the_limit(self):
        limiter = FixedWindowRateLimiter(3, 10)
        self.assertEqual([limiter.allow_request() for _ in range(3)], [True] * 3)

    def test_denies_after_limit_reached(self):
        limiter = FixedWindowRateLimiter(3, 10)
        for _ in range(3):
            limiter.allow_request()
        self.assertFalse(limiter.allow_request())
        self.assertFalse(limiter.allow_request())

    def test_denied_requests_are_not_counted_against_the_next_window(self):
        limiter = FixedWindowRateLimiter(1, 10)
        limiter.allow_request()
        for _ in range(5):
            limiter.allow_request()
        self.now += 10
        self.assertTrue(limiter.allow_request())
        self.assertEqual(limiter.remaining, 0)

    def test_remaining_counts_down(self):
        limiter = FixedWindowRateLimiter(3, 10)
        self.assertEqual(limiter.remaining, 3)
        limiter.allow_request()
        self.assertEqual(limiter.remaining, 2)
        limiter.allow_request()
        limiter.allow_request()
        self.assertEqual(limiter.remaining, 0)

    def test_remaining_never_goes_negative(self):
        limiter = FixedWindowRateLimiter(1, 10)
        for _ in range(4):
            limiter.allow_request()
        self.assertEqual(limiter.remaining, 0)

    def test_reading_remaining_does_not_consume_quota(self):
        limiter = FixedWindowRateLimiter(2, 10)
        for _ in range(5):
            limiter.remaining
        self.assertEqual(limiter.remaining, 2)
        self.assertTrue(limiter.allow_request())
        self.assertTrue(limiter.allow_request())
        self.assertFalse(limiter.allow_request())

    def test_window_resets_after_window_seconds(self):
        limiter = FixedWindowRateLimiter(2, 10)
        limiter.allow_request()
        limiter.allow_request()
        self.assertFalse(limiter.allow_request())
        self.now += 10
        self.assertTrue(limiter.allow_request())
        self.assertEqual(limiter.remaining, 1)

    def test_still_same_window_just_before_boundary(self):
        limiter = FixedWindowRateLimiter(1, 10)
        self.assertTrue(limiter.allow_request())
        self.now += 9.99
        self.assertFalse(limiter.allow_request())

    def test_remaining_reflects_a_new_window_without_a_request(self):
        limiter = FixedWindowRateLimiter(2, 10)
        limiter.allow_request()
        limiter.allow_request()
        self.now += 10
        self.assertEqual(limiter.remaining, 2)

    def test_windows_are_anchored_to_the_clock_not_to_first_request(self):
        limiter = FixedWindowRateLimiter(1, 10)
        self.now = 1009.0                  # window [1000, 1010)
        self.assertTrue(limiter.allow_request())
        self.now = 1010.0                  # new window, only 1s later
        self.assertTrue(limiter.allow_request())

    def test_not_a_rolling_window(self):
        limiter = FixedWindowRateLimiter(1, 10)
        self.now = 1003.0
        self.assertTrue(limiter.allow_request())
        self.now = 1012.0                  # 9s later but a new fixed window
        self.assertTrue(limiter.allow_request())
        self.now = 1019.0                  # same window as 1012
        self.assertFalse(limiter.allow_request())

    def test_skipping_several_windows_still_resets(self):
        limiter = FixedWindowRateLimiter(2, 10)
        limiter.allow_request()
        limiter.allow_request()
        self.now += 100
        self.assertEqual(limiter.remaining, 2)
        self.assertTrue(limiter.allow_request())

    def test_boundary_burst_allows_double(self):
        limiter = FixedWindowRateLimiter(3, 10)
        self.now = 1009.9
        first = [limiter.allow_request() for _ in range(3)]
        self.now = 1010.0
        second = [limiter.allow_request() for _ in range(3)]
        self.assertEqual(first + second, [True] * 6)

    def test_zero_max_requests_denies_everything(self):
        limiter = FixedWindowRateLimiter(0, 10)
        self.assertFalse(limiter.allow_request())
        self.assertEqual(limiter.remaining, 0)


if __name__ == '__main__':
    unittest.main()
