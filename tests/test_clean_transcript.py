import unittest

from clean_transcript import clean, normalize_punctuation


class CleanTranscriptTests(unittest.TestCase):
    def test_marks_longest_filler_before_shorter_overlap(self):
        self.assertEqual(clean("あのーです。", True), "[あのー]です。\n")

    def test_marks_repeated_fillers(self):
        self.assertEqual(clean("まあまあです。", True), "[まあ][まあ]です。\n")

    def test_normalizes_half_width_punctuation(self):
        self.assertEqual(
            normalize_punctuation("テスト, テスト. テスト?"),
            "テスト、 テスト。 テスト？",
        )

    def test_joins_split_sentence_and_keeps_paragraph_break(self):
        text = "これは途中で\n分割された文です。\n\n次の段落です."
        self.assertEqual(
            clean(text, False),
            "これは途中で分割された文です。\n\n次の段落です。\n",
        )

    def test_removes_line_start_timestamp(self):
        self.assertEqual(clean("[00:12:34] こんにちは。\n", False), "こんにちは。\n")


if __name__ == "__main__":
    unittest.main()
