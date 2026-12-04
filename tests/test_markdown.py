import unittest
from sitegen.markdown import parse_inline as pp

class TestParagraphs(unittest.TestCase):
    def test_plain(self):
        self.assertEqual(pp("hello"),"hello")

    def test_escaped(self):
        self.assertEqual(pp(r"\*not bold\*"), "*not bold*")
        self.assertEqual(pp(r"a\\b"), r"a\b")
        self.assertEqual(pp("end\\"), "end\\")

    def test_html_escaped(self):
        self.assertEqual(pp("<b>"), "&lt;b&gt;")
        self.assertEqual(pp(r"\<"), "&lt;")

    def test_code_inline(self):
        self.assertEqual(pp("a `b*c` d"), "a <code>b*c</code> d")
        self.assertEqual(pp(r"`a\`b`"), "<code>a`b</code>")
        self.assertEqual(pp("`unclosed"), "`unclosed")
        self.assertEqual(pp("`<x>`"), "<code>&lt;x&gt;</code>")

    def test_emphasis(self):
        self.assertEqual(pp("*bold*"), "<strong>bold</strong>")
        self.assertEqual(pp("_it_"), "<em>it</em>")
        self.assertEqual(pp("*_both_*"), "<strong><em>both</em></strong>")
        self.assertEqual(pp("_*both*_"), "<em><strong>both</strong></em>")
        self.assertEqual(pp("*a _b_ c*"), "<strong>a <em>b</em> c</strong>")
        self.assertEqual(pp("*a `x*y` b*"), "<strong>a <code>x*y</code> b</strong>")

    def test_emphasis_broken(self):
        self.assertEqual(pp("*oops"), "*oops")
        self.assertEqual(pp("*a _b* c_"), "<strong>a _b</strong> c_")
        self.assertEqual(pp(r"\*no\*"), "*no*")
        self.assertEqual(pp("*<x>*"), "<strong>&lt;x&gt;</strong>")

if __name__ == "__main__":
    unittest.main()