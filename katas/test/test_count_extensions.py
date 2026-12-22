import unittest

from katas.count_extensions import count_extensions


class TestCountExtensions(unittest.TestCase):
    def test_empty_list(self):
        self.assertEqual(count_extensions([]), {})

    def test_single_file(self):
        self.assertEqual(count_extensions(["notes.txt"]), {"txt": 1})

    def test_counts_per_extension(self):
        self.assertEqual(count_extensions(["a.py", "b.py", "c.txt"]), {"py": 2, "txt": 1})

    def test_extension_is_lowercased(self):
        self.assertEqual(count_extensions(["a.JPG", "b.jpg", "c.Jpg"]), {"jpg": 3})

    def test_only_the_last_dot_counts(self):
        self.assertEqual(count_extensions(["archive.tar.gz", "x.gz"]), {"gz": 2})

    def test_name_without_dot_has_no_extension(self):
        self.assertEqual(count_extensions(["Makefile", "README"]), {"": 2})

    def test_hidden_file_has_no_extension(self):
        self.assertEqual(count_extensions([".bashrc", ".gitignore"]), {"": 2})

    def test_hidden_file_with_extension(self):
        self.assertEqual(count_extensions([".config.json"]), {"json": 1})

    def test_name_ending_with_dot_has_no_extension(self):
        self.assertEqual(count_extensions(["notes."]), {"": 1})

    def test_example(self):
        files = ["notes.txt", "photo.JPG", "photo2.jpg", "archive.tar.gz", "Makefile", ".bashrc"]
        self.assertEqual(count_extensions(files), {"txt": 1, "jpg": 2, "gz": 1, "": 2})

    def test_does_not_modify_the_input(self):
        files = ["a.py", "b.py"]
        count_extensions(files)
        self.assertEqual(files, ["a.py", "b.py"])


if __name__ == '__main__':
    unittest.main()
