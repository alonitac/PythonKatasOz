"""Read the settings of a .env file."""


def parse_env_file(text):
    """
    Parses the text of a `.env` file (a list of environment variables) into a dictionary.

    Rules:
      - Blank lines and lines starting with `#` (after optional spaces) are ignored.
      - A setting looks like KEY=VALUE. Split on the FIRST `=` only,
        so the value itself may contain `=` (e.g. `URL=http://x.com/?a=1`).
      - Spaces around the key and around the value are removed.
      - `KEY=` gives an empty string
      - Lines without `=` are ignored.
      - Values are always strings (`PORT=8000` -> "8000").

    Args:
        text: the content of the file, as one string

    Returns:
        dict mapping each key to its value
    """
    vals = text.split("\n")
    result = dict()
    num = 0
    for i in vals:
        row = i.split("=", 1)
        if len(row) == 2:
            if row[0].startswith("export "):
                row[0] = row[0].split(" ", 1)[1]
            row[0] = row[0].strip()
            row[1] = row[1].strip(" \t\r")
            if len(row[1]) > 1 and row[1][0] == '"' and row[1][-1] == '"':
                row[1] = row[1][1:-1]
            if len(row[1]) > 1 and row[1][0] == "'" and row[1][-1] == "'":
                row[1] = row[1][1:-1]
            result[row[0]] = row[1]
            num = num + 1
    return result


if __name__ == "__main__":
    sample = """
# my app 
URL=http://localhost:8000/?debug=1
PORT = 8000
GREETING=hello
EMPTY=
"""
    print(parse_env_file(sample))
    # {'URL': 'http://localhost:8000/?debug=1', 'PORT': '8000', 'GREETING': 'hello', 'EMPTY': ''}
