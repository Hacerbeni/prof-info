import unittest

from main import chercher_connaissances


class KnowledgeSearchTests(unittest.TestCase):
    def test_matches_accented_keywords_and_returns_references(self):
        context = chercher_connaissances("À quoi sert la mémoire vive (RAM) ?")

        self.assertIn("Sujet : COMPOSANTS", context)
        self.assertIn("Références :", context)
        self.assertIn("kingston.com", context)

    def test_keyword_matching_does_not_match_inside_other_words(self):
        context = chercher_connaissances("Je programme une application Python.")

        self.assertNotIn("Sujet : COMPOSANTS", context)
        self.assertIn("Sujet : PYTHON", context)

    def test_returns_empty_context_when_no_topic_matches(self):
        context = chercher_connaissances("Quelle est la météo aujourd'hui ?")

        self.assertEqual("", context)


if __name__ == "__main__":
    unittest.main()
