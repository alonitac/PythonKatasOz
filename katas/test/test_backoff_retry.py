import unittest
from unittest import mock

from katas.backoff_retry import retry_with_backoff


class Flaky:
    """Fails `failures` times, then returns 'ok'."""

    def __init__(self, failures, exc=ConnectionError):
        self.failures = failures
        self.exc = exc
        self.calls = 0

    def __call__(self):
        self.calls += 1
        if self.calls <= self.failures:
            raise self.exc(f"failure {self.calls}")
        return "ok"


class TestBackoffRetry(unittest.TestCase):
    def setUp(self):
        patcher = mock.patch("time.sleep")
        self.sleep = patcher.start()
        self.addCleanup(patcher.stop)

    def delays(self):
        return [c.args[0] for c in self.sleep.call_args_list]

    def test_returns_result_without_retry_or_sleep(self):
        op = Flaky(0)
        self.assertEqual(retry_with_backoff(op, retries=3, base_delay=1), "ok")
        self.assertEqual(op.calls, 1)
        self.sleep.assert_not_called()

    def test_retries_until_success(self):
        op = Flaky(2)
        self.assertEqual(retry_with_backoff(op, retries=5, base_delay=1), "ok")
        self.assertEqual(op.calls, 3)

    def test_delay_doubles_on_each_failure(self):
        retry_with_backoff(Flaky(3), retries=5, base_delay=1.5)
        self.assertEqual(self.delays(), [1.5, 3.0, 6.0])

    def test_reraises_last_exception_when_exhausted(self):
        op = Flaky(10)
        with self.assertRaises(ConnectionError) as ctx:
            retry_with_backoff(op, retries=2, base_delay=1)
        self.assertEqual(str(ctx.exception), "failure 3")

    def test_total_calls_is_retries_plus_one(self):
        op = Flaky(10)
        with self.assertRaises(ConnectionError):
            retry_with_backoff(op, retries=4, base_delay=1)
        self.assertEqual(op.calls, 5)

    def test_does_not_sleep_after_the_final_failure(self):
        with self.assertRaises(ConnectionError):
            retry_with_backoff(Flaky(10), retries=3, base_delay=1)
        self.assertEqual(self.delays(), [1, 2, 4])

    def test_zero_retries_calls_once_and_raises(self):
        op = Flaky(1)
        with self.assertRaises(ConnectionError):
            retry_with_backoff(op, retries=0, base_delay=1)
        self.assertEqual(op.calls, 1)
        self.sleep.assert_not_called()

    def test_success_on_last_allowed_attempt(self):
        op = Flaky(3)
        self.assertEqual(retry_with_backoff(op, retries=3, base_delay=1), "ok")
        self.assertEqual(op.calls, 4)

    def test_other_exception_types_are_retried_and_reraised(self):
        with self.assertRaises(ValueError):
            retry_with_backoff(Flaky(10, ValueError), retries=1, base_delay=1)


if __name__ == '__main__':
    unittest.main()
