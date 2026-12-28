"""Retry a flaky operation with exponential backoff."""

import time


def retry_with_backoff(operation, retries, base_delay):
    """
    Retries a failing operation (e.g. an HTTP request) with increasing wait times
    between attempts, so you don't hammer an overwhelmed service with rapid retries.

    Call operation(). If it raises, wait base_delay * 2^attempt seconds
    (attempt starts at 0) using time.sleep(), then try again.
    If all retries are exhausted, the last exception is re-raised.
    Do NOT use third-party retry libraries (e.g. tenacity).
    Do not sleep after the final failed attempt.

    Args:
        operation:  a zero-argument function (e.g. a database query or HTTP call)
        retries:    maximum number of retries after the first call (total calls <= retries + 1)
        base_delay: base delay in seconds; doubles on each successive failure

    Returns:
        whatever operation() returned on its first successful call

    Raises:
        Exception: re-raises the last exception if all retries are exhausted
    """
    for i in range(retries + 1):
        try:
            res = operation()
            return res
        except Exception as e:
            if i == retries:
                raise e
            time.sleep(base_delay * 2**i)


if __name__ == "__main__":
    attempt = 0

    def flaky():
        global attempt
        attempt += 1
        if attempt < 3:
            raise ConnectionError("Service unavailable")
        return "ok"

    print(
        retry_with_backoff(flaky, retries=3, base_delay=1.0)
    )  # ok  (called 3 times, slept 1s then 2s)
