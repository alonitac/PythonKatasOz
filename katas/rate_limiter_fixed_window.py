"""Limit requests per fixed time window."""
import time


class FixedWindowRateLimiter:
    """
    Controls how many requests a client can make within a fixed-length time window,
    such as "no more than 10 requests per minute".

    The window is anchored to the clock (e.g. 00:00-00:01, 00:01-00:02) rather
    than rolling from each client's first request. When the window resets, the
    counter starts from zero.

    This is the simplest rate-limiting strategy and is widely used in APIs and
    web servers (e.g. GitHub's 5000 req/hr limit resets at the top of each hour).

    Use time.time() as the clock. The window number is int(now // window_seconds),
    so windows are aligned to multiples of window_seconds since the epoch.

    Drawback: a client can make 2x the allowed requests around a window boundary
    (max at the end of one window + max at the start of the next).

    Args:
        max_requests: maximum number of requests allowed per window
        window_seconds: length of each fixed window in seconds
    """

    def __init__(self, max_requests, window_seconds):
        raise NotImplementedError("__init__ not implemented.")

    def allow_request(self):
        """
        Checks whether an incoming request is allowed in the current window.

        If the current time has moved past the window boundary, the window resets
        and the counter starts from zero before evaluating the request.

        Returns:
            True  if the request is within the allowed limit for this window
            False if the limit has already been reached for this window
        """
        raise NotImplementedError("allow_request() not implemented.")

    @property
    def remaining(self):
        """
        Returns how many requests are still allowed in the current window.
        Does NOT reset the window or increment the counter.

        Returns:
            int: remaining allowed requests (0 if the limit is exhausted)
        """
        raise NotImplementedError("remaining not implemented.")


if __name__ == '__main__':
    # Allow up to 3 requests per 2-second window
    limiter = FixedWindowRateLimiter(max_requests=3, window_seconds=2)

    # Burst of 3 requests - all allowed
    for i in range(3):
        print(f"Request {i + 1}:", limiter.allow_request())  # True x3

    # 4th request in the same window - denied
    print("Request 4 (same window):", limiter.allow_request())  # False
    print("Remaining:", limiter.remaining)  # 0

    # Wait for the window to reset
    time.sleep(2)

    # New window - counter resets
    print("Request 5 (new window):", limiter.allow_request())  # True
    print("Remaining:", limiter.remaining)  # 2
