import json
import tempfile
import unittest
from pathlib import Path
from hzlmaminirinarh_kit import load_corpus, random_excerpt, search_excerpts, validate_corpus


class KitTests(unittest.TestCase):
    def test_hierarchical_load_search_and_validate(self):
        sample = {
            "titre": "Test",
            "chapitres": [
                {
                    "numero": 1,
                    "titre": "Cahier 1",
                    "entrees": [
                        {"numero": "1", "paragraphes": ["Miséricorde et confiance."]},
                        {"numero": "2", "paragraphes": ["Moment présent."]},
                    ],
                }
            ],
        }
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "corpus.json"
            p.write_text(json.dumps(sample), encoding="utf-8")
            res = validate_corpus(p)
            self.assertTrue(res["ok"])
            self.assertEqual(res["count"], 2)
            items = load_corpus(p, lang="fr")
            self.assertEqual(len(search_excerpts(items, query="misericorde")), 1)
            self.assertIsNotNone(random_excerpt(items, chapitre=1))

    def test_invalid_empty_text(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.jsonl"
            p.write_text('{"numero": "10", "texte": ""}\n', encoding="utf-8")
            res = validate_corpus(p)
            self.assertFalse(res["ok"])
            self.assertEqual(len(res["errors"]), 1)


if __name__ == "__main__":
    unittest.main()
