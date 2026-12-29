import unittest
from app.quality import clean_citations, is_bibliography, needs_citations, rerank, strip_paper_refs, windows

class QualityTest(unittest.TestCase):
    def test_citations(self):
        self.assertEqual(clean_citations("A [1, 2]. B [39]. C [S3].", 5), "A [1][2]. B. C [3].")
        self.assertTrue(needs_citations("QML helps."))
        self.assertFalse(needs_citations("The sources do not contain the answer."))

    def test_context(self):
        self.assertEqual(strip_paper_refs("known [3], [5–7] today"), "known, today")
        self.assertTrue(is_bibliography(["REFERENCES"]))
        self.assertFalse(is_bibliography(["A. Reference architecture"]))

    def test_rerank(self):
        text = "x" * 3000 + " target"
        self.assertTrue(any("target" in w for w in windows(text)))
        best = rerank("q", [(1, "no"), (2, text)], 1, lambda q, ps: [float("target" in p) for p in ps])
        self.assertEqual(best, [2])
