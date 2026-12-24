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

    ver_a = list(map(int, a.split(".")))
    ver_b = list(map(int, b.split(".")))

    size_ver_a = len(ver_a)
    size_ver_b = len(ver_b)

    if size_ver_a > size_ver_b:
        size = size_ver_a
        for i in range(size_ver_a - size_ver_b):
            ver_b.append(0)
    else:
        size = size_ver_b
        for i in range(size_ver_b - size_ver_a):
            ver_a.append(0)

    for i in range(size):
        if ver_a[i] > ver_b[i]:
            return 1
        elif ver_a[i] < ver_b[i]:
            return -1

    return 0 


if __name__ == '__main__':
    print(compare_versions("1.2.0", "1.10.0"))   # -1
    print(compare_versions("2.0", "2.0.0"))      # 0
    print(compare_versions("0.9.1", "0.9"))      # 1
