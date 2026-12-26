import unittest
from block_functions import heading_to_html_node, paragraph_to_html_node, quote_to_html_node, unordered_list_to_html_node, ordered_list_to_html_node, code_to_html_node, markdown_to_html_node

class test_markdown_to_html(unittest.TestCase):

    def test_heading_helper_to_html(self):
        test_markdown = "### This is a **test**"
        actual_html = "<h3>This is a <b>test</b></h3>"

        html_node = heading_to_html_node(test_markdown)
        self.assertEqual(html_node.to_html(), actual_html)

    def test_paragraph_helper_to_html(self):
        md = """
This is **bolded** paragraph
text in a p
tag here"""

        node = paragraph_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html,"<p>This is <b>bolded</b> paragraph text in a p tag here</p>")


    def test_quote_helper_to_html(self):
        md = '''> This is a quote.
> New line where the blockquote continues with the > symbol.
> Still continues if you do not change the paragraph in Markdown.'''

        actual_html = "<blockquote>This is a quote. New line where the blockquote continues with the > symbol. Still continues if you do not change the paragraph in Markdown.</blockquote>"
        node = quote_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, actual_html)

    def test_unordered_list_helper_to_html(self):
        md = '''- Hello
    - There
    - **General**
    - _Kenobi_
    '''

        actual_html = "<ul><li>Hello</li><li>There</li><li><b>General</b></li><li><i>Kenobi</i></li></ul>"
        node = unordered_list_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, actual_html)

    def test_ordered_list_helper_to_html(self):
        md = '''1. I
    2. have
    3. the
    4. **high**
    5. _ground,_
    6. Anakin
    '''
        actual_html = "<ol><li>I</li><li>have</li><li>the</li><li><b>high</b></li><li><i>ground,</i></li><li>Anakin</li></ol>"
        node = ordered_list_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, actual_html)

    def test_code_helper_to_html(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        actual_html = "<pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre>"
        node = code_to_html_node(md)
        html = node.to_html()
        self.assertEqual(html, actual_html)

    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_heading(self):
        test_markdown = "# _This is a first heading_\n\n## This is a second heading\n\n### This is a **test**"
        actual_html = "<div><h1><i>This is a first heading</i></h1><h2>This is a second heading</h2><h3>This is a <b>test</b></h3></div>"

        html_node = markdown_to_html_node(test_markdown)
        self.assertEqual(html_node.to_html(), actual_html)

    def test_list(self):
        md = '''
- Hello
- There
- **General**
- _Kenobi_

1. I
2. have
3. the
4. **high**
5. _ground,_
6. Anakin
'''

        actual_html = """<div><ul><li>Hello</li><li>There</li><li><b>General</b></li><li><i>Kenobi</i></li></ul><ol><li>I</li><li>have</li><li>the</li><li><b>high</b></li><li><i>ground,</i></li><li>Anakin</li></ol></div>"""
        html_node = markdown_to_html_node(md)
        self.assertEqual(html_node.to_html(), actual_html)


    def test_quote(self):
        md = """> This is a quote.
> New line where the blockquote continues with the > symbol.
> Still continues if you do not change the paragraph in Markdown."""
    
        actual_html = "<div><blockquote>This is a quote. New line where the blockquote continues with the > symbol. Still continues if you do not change the paragraph in Markdown.</blockquote></div>"

        html_node = markdown_to_html_node(md)
        self.assertEqual(html_node.to_html(), actual_html)

    def test_mix(self):
        md = """
# _This is a first heading_

> This is a quote.
> New line where the blockquote continues with the > symbol.
> Still continues if you do not change the paragraph in Markdown.

- Hello
- There
- **General**
- _Kenobi_

## This is a second heading

1. I
2. have
3. the
4. **high**
5. _ground,_
6. Anakin

```
This is text that _should_ remain
the **same** even with inline stuff
```

### This is a **test**

This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here
"""

        actual_html = "<div><h1><i>This is a first heading</i></h1><blockquote>This is a quote. New line where the blockquote continues with the > symbol. Still continues if you do not change the paragraph in Markdown.</blockquote><ul><li>Hello</li><li>There</li><li><b>General</b></li><li><i>Kenobi</i></li></ul><h2>This is a second heading</h2><ol><li>I</li><li>have</li><li>the</li><li><b>high</b></li><li><i>ground,</i></li><li>Anakin</li></ol><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre><h3>This is a <b>test</b></h3><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>"

        html_node = markdown_to_html_node(md)
        self.assertEqual(html_node.to_html(), actual_html)

if __name__ == "__main__":
    unittest.main()
