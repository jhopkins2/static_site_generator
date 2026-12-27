import unittest
from markdown_extraction import extract_title

class TestExtractTitle(unittest.TestCase):

    def test_simple_case(self):
        md = "# Hello"
        actual_title = "Hello"

        computed_title = extract_title(md)
        self.assertEqual(computed_title, actual_title)

    def test_more_whitespace(self):
        md = "#    Hello There, General Kenobi    "
        actual_title = "Hello There, General Kenobi"

        computed_title = extract_title(md)
        self.assertEqual(computed_title, actual_title)

    def test_title_after_content(self):
        md = "My name is Michael J. Caboose\n# and I hate babies.\nFuck you unit tests."
        actual_title = "and I hate babies."

        computed_title = extract_title(md)
        self.assertEqual(computed_title, actual_title)

    def test_only_h2(self):
        md = "## Hello There\n## General Kenobi\n## Michael J. Caboose"

        with self.assertRaises(ValueError):
            extract_title(md)

    def test_empty_headings(self):
        md = "# \n## Fuck you\n"

        with self.assertRaises(ValueError):
            extract_title(md)


if __name__ == "__main__":
    unittest.main()

