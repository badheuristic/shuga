import unittest
from sitegen.markdown import parse_blocks as parse

# TODO: refactor all the paragraph tests to a signel test function with subtests

class TestParagraphs(unittest.TestCase):
    def test_empty_input(self):
        self.assertEqual(parse(""), "")

    def test_paragraph(self):
        self.assertEqual(parse("Hello, World."), "<p>Hello, World.</p>")
    
    def test_multiline_with_empty_line(self):
        self.assertEqual(
            parse("This is one paragraph.\n\nThis is another paragraph."),
            "<p>This is one paragraph.</p>\n<p>This is another paragraph.</p>"
        )

    def test_multiline_no_empty_lines_punctuation(self):
        self.assertEqual(
            parse("This is one paragraph.\nThis is the same paragraph."),
            "<p>This is one paragraph. This is the same paragraph.</p>"
        )
    
    def test_multiline_no_empty_lines(self):
        self.assertEqual(
            parse("This is the\nsame line."),
            "<p>This is the same line.</p>"
        )

    def test_two_empty_lines(self):
        self.assertEqual(parse("\n\n"), "")

    def test_heading_one(self):
        self.assertEqual(
            parse("# Heading 1"),
            "<h1>Heading 1</h1>"
        )

    def test_heading_with_paragraph(self):
        self.assertEqual(
            parse("An introduction.\n\n# Heading 1"),
            "<p>An introduction.</p>\n<h1>Heading 1</h1>"
        )

    def test_heading_levels(self):
        self.assertEqual(
            parse("## Heading 2"),
            "<h2>Heading 2</h2>"
        )
        self.assertEqual(
            parse("### Heading 3"),
            "<h3>Heading 3</h3>"
        )

        self.assertEqual(
            parse("###### Heading 6"),
            "<h6>Heading 6</h6>"
        )

    def test_way_too_many_hashes(self):
        self.assertEqual(
            parse("####### Heading 7"),
            "<p>####### Heading 7</p>"
        )

if __name__ == "__main__":
    unittest.main()