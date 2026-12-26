"""Read the settings of a .env file."""


def parse_env_file(text):
    """
    Parses the text of a `.env` file (a list of environment variables) into a dictionary.

    Rules:
      - Blank lines and lines starting with `#` (after optional spaces) are ignored.
      - A setting looks like KEY=VALUE. Split on the FIRST `=` only,
        so the value itself may contain `=` (e.g. `URL=http://x.com/?a=1`).
      - Spaces around the key and around the value are removed.
      - `KEY=` gives an empty string.
      - Lines without `=` are ignored.
      - Values are always strings (`PORT=8000` -> "8000").

    Args:
        text: the content of the file, as one string

    Returns:
        dict mapping each key to its value
    """
    #raise NotImplementedError("parse_env_file not implemented.")


    file_lines = text.splitlines()
    parsed_env = {}
    for line in file_lines:
        if not line.strip() or line[0] == '#' or '=' not in line :
            continue
        line = line.strip()    

        duo = line.split("=",1)
        parsed_env[duo[0].strip()] = duo[1].strip()
    return parsed_env    






if __name__ == '__main__':
    sample = """
# my app
URL=http://localhost:8000/?debug=1
PORT = 8000
GREETING=hello
EMPTY=
"""
    print(parse_env_file(sample))
    # {'URL': 'http://localhost:8000/?debug=1', 'PORT': '8000', 'GREETING': 'hello', 'EMPTY': ''}
