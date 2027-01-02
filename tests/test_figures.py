import unittest
from app.figures import label_of, present, relevant

CAPTION = "Figure 3: Application landscape"

class FiguresTest(unittest.TestCase):
    def test_label_is_the_caption_not_the_description(self):
        self.assertEqual(label_of("The image shows six applications\nCaption: " + CAPTION), CAPTION)
        self.assertEqual(label_of("A logo"), "Related figure")

    def test_nearby_caption_alone_does_not_open(self):
        self.assertFalse(relevant("What is QSVM?", "QSVMs map data.\n" + CAPTION, CAPTION))
        self.assertTrue(relevant("What is QSVM?", "Figure 3 illustrates the range.", CAPTION))

    def test_asking_for_a_figure(self):
        self.assertTrue(relevant("Show me the diagram", "text", CAPTION))
        self.assertFalse(relevant("What is in Figure 2?", "text", CAPTION))

    def test_at_most_two_open_and_no_repeats(self):
        blocks = [{"type": "image", "url": u, "caption": "x", "source": "S1"} for u in "abcc"]
        out = present(blocks, [{"text": ""}], "show the images")
        self.assertEqual([b["open"] for b in out], [True, True, False])
