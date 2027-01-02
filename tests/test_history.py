import unittest
from app.history import accept_rewrite, needs_rewrite, recent_turns

class HistoryTest(unittest.TestCase):
    def test_only_follow_ups_are_rewritten(self):
        self.assertTrue(needs_rewrite("What are its main limitations?"))
        self.assertTrue(needs_rewrite("And for part-time staff?"))
        self.assertFalse(needs_rewrite("How many vacation days does a new employee earn?"))

    def test_turns_drop_citations_and_media(self):
        messages = [{"role": "user", "text": "What is QSVM?"},
                    {"role": "assistant", "blocks": [{"type": "text", "text": "A classifier [1]."}, {"type": "image"}]}]
        self.assertEqual(recent_turns(messages), "user: What is QSVM?\nassistant: A classifier .")

    def test_bad_rewrite_falls_back(self):
        self.assertEqual(accept_rewrite('"What are QSVM limits?"', "its limits?"), "What are QSVM limits?")
        self.assertEqual(accept_rewrite("Sure!\nHere it is", "its limits?"), "its limits?")
        self.assertEqual(accept_rewrite("", "its limits?"), "its limits?")
