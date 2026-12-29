"""Compare two package version numbers."""


def compare_versions(a, b):
    """
    Compares two version strings such as "1.10.2" (the format used by Python packages).

    A version is a few non-negative integers separated by dots. Compare them from left to right,
    as NUMBERS (so 1.10 is newer than 1.9). A missing part counts as 0,
    so "1.0" and "1.0.0" are equal. Leading zeros are ignored ("1.01" equals "1.1").

    Args:
        a: version string
        b: version string

    Returns:
        -1 if a is older than b, 1 if a is newer than b, 0 if they are the same version
    """
    a = a.split('.')
    b = b.split('.')

    shorter = a if min(len(a), len(b)) == len(a) else b

    for i in range(min(len(a), len(b)), max(len(a), len(b))):
        shorter.append(0)

    for i in range(len(a)):
        if int(a[i]) > int(b[i]):
            return 1
        if int(a[i]) < int(b[i]):
            return -1

    return 0


if __name__ == '__main__':
    print(compare_versions("1.2.0", "1.10.0"))   # -1
    print(compare_versions("2.0", "2.0.0"))      # 0
    print(compare_versions("0.9.1", "0.9"))      # 1
    print(compare_versions("0.9", "0.9.1"))
