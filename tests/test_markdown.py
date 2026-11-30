import unittest
from sitegen.markdown import parse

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

if __name__ == "__main__":
    unittest.main()