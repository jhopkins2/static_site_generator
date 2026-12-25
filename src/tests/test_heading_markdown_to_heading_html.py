import unittest
from block_functions import heading_to_html_node

class test_markdown_to_html(unittest.TestCase):

    def test_heading_markdown_to_html(self):
        test_markdown = "### This is a **test**"
        actual_html = "<h3>This is a <b>test</b></h3>"

        html_node = heading_to_html_node(test_markdown)
        self.assertEqual(html_node.to_html(), actual_html)


if __name__ == "__main__":
    unittest.main()
