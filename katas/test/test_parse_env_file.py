import unittest

from katas.parse_env_file import parse_env_file


class TestParseEnvFile(unittest.TestCase):
    def test_empty_text(self):
        self.assertEqual(parse_env_file(""), {})

    def test_simple_settings(self):
        self.assertEqual(parse_env_file("A=1\nB=two"), {"A": "1", "B": "two"})

    def test_values_are_strings(self):
        self.assertEqual(parse_env_file("PORT=8000"), {"PORT": "8000"})

    def test_blank_lines_and_comments_are_ignored(self):
        text = "\n# a comment\nA=1\n   \n   # indented comment\nB=2\n"
        self.assertEqual(parse_env_file(text), {"A": "1", "B": "2"})

    def test_splits_on_first_equals_only(self):
        text = "URL=http://x.com/?a=1&b=2"
        self.assertEqual(
            parse_env_file(text),
            {"URL": "http://x.com/?a=1&b=2"},
        )

    def test_spaces_around_key_and_value_are_stripped(self):
        self.assertEqual(parse_env_file("  A  =  hello  "), {"A": "hello"})

    def test_empty_value(self):
        self.assertEqual(parse_env_file("EMPTY="), {"EMPTY": ""})

    def test_line_without_equals_is_ignored(self):
        self.assertEqual(parse_env_file("garbage\nA=1"), {"A": "1"})

    def test_last_duplicate_wins(self):
        self.assertEqual(parse_env_file("A=1\nA=2"), {"A": "2"})

    def test_windows_line_endings(self):
        self.assertEqual(parse_env_file("A=1\r\nB=2\r\n"), {"A": "1", "B": "2"})

    def test_full_example(self):
        text = """
# my app
URL=http://localhost:8000/?debug=1
PORT = 8000
GREETING=hello
EMPTY=
"""
        self.assertEqual(parse_env_file(text), {
            "URL": "http://localhost:8000/?debug=1",
            "PORT": "8000",
            "GREETING": "hello",
            "EMPTY": "",
        })


if __name__ == '__main__':
    unittest.main()
