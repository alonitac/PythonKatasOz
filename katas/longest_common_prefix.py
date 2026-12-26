"""Longest shared prefix of two strings."""


def longest_common_prefix(left, right):
    """
    Returns the longest string that is a prefix of both inputs.

    Comparison is case-sensitive. When the strings share nothing, or either
    argument is empty, the result is an empty string.

    Args:
        left: first string
        right: second string

    Returns:
        the shared prefix

    Example:
        longest_common_prefix("interspecies", "interstellar") -> "inters"
    """

    """
    # pythonic way:
    # res = ""
    for l, r in zip(left, right):
        if l != r:
            break
        
        res += l

    return res
    """

    res = ''

    for i in range(min(len(left), len(right))):
        if left[i] == right[i]:
            res += left[i]
        else:
            return res
    return res


if __name__ == '__main__':
    print(longest_common_prefix("interspecies", "interstellar"))  # inters
    print(longest_common_prefix("dog", "cat"))                    # empty
