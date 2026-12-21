"""Find the value that 95% of the measurements stay under."""
import math  # handy for rounding up


def percentile(values, p):
    """
    Returns the p-th percentile of a list of numbers, using the "nearest-rank" method.

    Engineers describe latency this way: "p95 = 80 ms" means that 95% of the
    requests were answered in 80 ms or less.

    Nearest-rank method:
      1. sort the values from small to large (use sorted() to avoid modifying the input list)
      2. rank = ceil(p / 100 * len(values))
      3. the answer is the value at that rank (ranks start at 1)

    The input list must not be modified.

    Args:
        values: a non-empty list of numbers (e.g. response times in ms)
        p:      the percentile, with 0 < p <= 100

    Returns:
        the value at the p-th percentile (always one of the values in the list)

    Raises:
        ValueError: if values is empty, or p is not in the range 0 < p <= 100
    """
    if values == []:
        raise ValueError("values is empty")
    elif p <= 0 or p > 100:
        raise ValueError("p is out of range")

    sorted_values = sorted(values)

    rank = math.ceil(p / 100 * len(sorted_values))

    return sorted_values[rank - 1]

if __name__ == '__main__':
    times_ms = [12, 15, 11, 90, 14, 13, 16, 12, 18, 250]
    print(percentile(times_ms, 50))   # 14
    print(percentile(times_ms, 90))   # 90
    print(percentile(times_ms, 95))   # 250
