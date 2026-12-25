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

    if len(a) == 0 or len(b) == 0:
        raise ValueError("version segments must be with a one number at least")

    pre_listed_include_leading_a = a
    pre_listed_include_leading_b = b


# removing leading zero's
    current_index_a = 0
    current_index_b = 0
    if len(pre_listed_include_leading_a) > 1:
        while((current_index_a < len(pre_listed_include_leading_a)) and pre_listed_include_leading_a[current_index_a] == '0'):
            current_index_a += 1
        if pre_listed_include_leading_a[current_index_a] == '.':
            current_index_a -= 1

    if len(pre_listed_include_leading_b) > 1:
            while((current_index_b < len(pre_listed_include_leading_b)) and pre_listed_include_leading_b[current_index_b] == '0'):
                current_index_b += 1
            if pre_listed_include_leading_b[current_index_b] == '.':
                current_index_b -= 1        



# actual comparision of the both lists
    level = 0
    listed_a = pre_listed_include_leading_a[current_index_a:].split(".")
    listed_b = pre_listed_include_leading_b[current_index_b:].split(".")


    
    if len(listed_a) > len(listed_b):
        listed_b += ['0'] * (len(listed_a) - len(listed_b))
    elif  len(listed_b) > len(listed_a):
        listed_a += ['0'] * (len(listed_b) - len(listed_a))
    

    min_length = min(len(listed_a), len(listed_b))
    while ( level < min_length):
        temp_ceil1 = int(listed_a[level])
        temp_ceil2 = int(listed_b[level])

        if temp_ceil1 < temp_ceil2:
            return -1
        elif temp_ceil2 < temp_ceil1:
            return 1

        level = level + 1
    return 0    




if __name__ == '__main__':
    print(compare_versions("1.2.0", "1.10.0"))   # -1
    print(compare_versions("2.0", "2.0.0"))      # 0
    print(compare_versions("0.9.1", "0.9"))      # 1
    print(compare_versions("10.2.1.5.3", "10"))  # 1

    # --- edge cases ---
    # Missing parts count as 0 (equal versions of different length)
    print(compare_versions("1.0", "1.0.0"))          # 0
    print(compare_versions("1", "1.0.0.0"))          # 0
    print(compare_versions("0", "0.0.0"))            # 0
    # Different length, but the extra part is not zero
    print(compare_versions("1.0.1", "1"))            # 1
    print(compare_versions("1", "1.0.1"))            # -1
    print(compare_versions("1.0.0.0.0.1", "1"))      # 1
    print(compare_versions("0.0.1", "0"))            # 1
    # Numbers, not text (10 > 9)
    print(compare_versions("1.9", "1.10"))           # -1
    print(compare_versions("1.10", "1.9"))           # 1
    print(compare_versions("10", "9"))               # 1
    print(compare_versions("9", "10"))               # -1
    print(compare_versions("1.2", "1.10.0"))         # -1
    # Leading zeros are ignored
    print(compare_versions("1.01", "1.1"))           # 0
    print(compare_versions("1.001.0", "1.1"))        # 0
    print(compare_versions("00.1", "0.1"))           # 0
    print(compare_versions("1.02", "1.1"))           # 1
    # Identical versions
    print(compare_versions("1.2.3", "1.2.3"))        # 0
    # An earlier part decides, even if later parts are bigger
    print(compare_versions("2.0", "1.99.99"))        # 1
    print(compare_versions("1.99.99", "2.0"))        # -1
