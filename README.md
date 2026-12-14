# HZLMaminirinaRH-kit

Outils légers (zéro dépendance) pour charger, rechercher et valider des corpus structurés en **JSON** (format hiérarchique `chapitres -> entrees -> paragraphes`) ou **JSONL**.

## Installation

```bash
pip install hzlmaminirinarh-kit
```

## Validation CLI

```bash
corpus-check docs/data/petit_journal_fr.json
```

## Utilisation Python

```python
from hzlmaminirinarh_kit import load_corpus, search_excerpts, random_excerpt, validate_corpus

excerpts = load_corpus("docs/data/petit_journal_fr.json", lang="fr")
hits = search_excerpts(excerpts, query="miséricorde", chapitre=1)
sample = random_excerpt(excerpts)
report = validate_corpus("docs/data/petit_journal_fr.json")
```
