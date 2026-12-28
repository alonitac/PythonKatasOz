"""Count the files in a folder by their extension."""


def count_extensions(filenames):
    """
    Counts how many files there are of each extension.

    The extension is the part of the name after the LAST dot, in lowercase
    ("photo.JPG" -> "jpg", "archive.tar.gz" -> "gz").

    Files that have no extension are counted under the empty string "":
      - names without a dot ("Makefile")
      - hidden files whose only dot is the first character (".bashrc")
      - names that end with a dot ("notes.")

    Args:
        filenames: list of file name strings (no folders, no slashes)

    Returns:
        dict mapping each extension to the number of files that have it
    """
    res = dict()
    for file in filenames:
        parts = file.split(".")
        if len(parts) > 1 and parts[0] != "":
            ext = parts[len(parts) - 1].lower()
            if ext in res.keys():
                res[ext] = res[ext] + 1
            else:
                res[ext] = 1
        else:
            if len(parts) > 2:
                ext = parts[len(parts) - 1].lower()
                if ext in res.keys():
                    res[ext] = res[ext] + 1
                else:
                    res[ext] = 1
            elif "" in res.keys():
                res[""] = res[""] + 1
            else:
                res[""] = 1
    return res


if __name__ == "__main__":
    files = [
        "notes.txt",
        "photo.JPG",
        "photo2.jpg",
        "archive.tar.gz",
        "Makefile",
        ".bashrc",
    ]
    print(count_extensions(files))  # {'txt': 1, 'jpg': 2, 'gz': 1, '': 2}
