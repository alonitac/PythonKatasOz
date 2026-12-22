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
    alist = a.split(".")
    if len(alist) < 3:
        if len(alist) < 2:
            alist.append("0")
        alist.append("0")
    blist = b.split(".")
    if len(blist) < 3:
        if len(blist) < 2:
            blist.append("0")
        blist.append("0")
    
    for i in range(3):
        if int(alist[i]) > int(blist[i]):
            return 1
        elif int(alist[i]) < int(blist[i]):
            return -1
    return 0

if __name__ == '__main__':
    print(compare_versions("1.2.0", "1.10.0"))   # -1
    print(compare_versions("2.0", "2.0.0"))      # 0
    print(compare_versions("0.9.1", "0.9"))      # 1
