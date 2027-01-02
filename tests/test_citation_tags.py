import unittest
from app.quality import clean_citations, needs_citations

class LongTagTest(unittest.TestCase):
    def test_long_tags_become_numbers(self):
        for raw in ("a [SOURCE 1].", "a [Source [1]].", "a SOURCE [1]."):
            self.assertEqual(clean_citations(raw, 3), "a [1].", raw)
        self.assertEqual(clean_citations("a [Sources 1, 2].", 3), "a [1][2].")
        self.assertFalse(needs_citations(clean_citations("a [SOURCE 1].", 3)))

    def test_unknown_numbers_and_normal_text(self):
        self.assertEqual(clean_citations("a [SOURCE 9].", 3), "a.")
        self.assertEqual(clean_citations("the data source [2] is old", 3), "the data source [2] is old")
