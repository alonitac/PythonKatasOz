"""Longest shared prefix of two strings."""


def longest_common_prefix(left, right):
    """
    Returns the longest string that is a prefix of both inputs.

    Comparison is case-sensitive. If either string is empty or they share
    no prefix, the result is an empty string.

    Args:
        left: first string
        right: second string

    Returns:
        The shared prefix.

    Example:
        longest_common_prefix("interspecies", "interstellar") -> "inters"
    """
    limit = min(len(left), len(right))
    counter = 0

    for i in range(limit):
        if left[i] != right[i]:
            break
        counter += 1

    return left[:counter]


if __name__ == "__main__":
    print(longest_common_prefix("interspecies", "interstellar"))
    print(longest_common_prefix("dog", "cat"))