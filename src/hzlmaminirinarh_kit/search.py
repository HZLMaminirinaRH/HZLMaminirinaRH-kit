import random
import unicodedata
from typing import Any


def _fold(text: str) -> str:
    nfkd = unicodedata.normalize("NFKD", text)
    return "".join(c for c in nfkd if not unicodedata.combining(c)).lower()


def search_excerpts(
    excerpts: list[dict[str, Any]],
    query: str | None = None,
    chapitre: int | str | None = None,
    numero: str | None = None,
    lang: str | None = None,
) -> list[dict[str, Any]]:
    res = excerpts
    if lang is not None:
        l_norm = lang.strip().lower()
        res = [e for e in res if str(e.get("lang") or "").lower() == l_norm]
    if chapitre is not None:
        c_norm = str(chapitre).strip()
        res = [e for e in res if str(e.get("chapitre") or "") == c_norm]
    if numero is not None:
        n_norm = str(numero).strip()
        res = [e for e in res if str(e.get("numero") or "") == n_norm]
    if query:
        q_norm = _fold(query.strip())
        res = [e for e in res if q_norm in _fold(e.get("texte", "")) or q_norm == _fold(str(e.get("numero") or ""))]
    return res


def random_excerpt(
    excerpts: list[dict[str, Any]],
    chapitre: int | str | None = None,
    lang: str | None = None,
    rng: random.Random | None = None,
) -> dict[str, Any] | None:
    pool = search_excerpts(excerpts, chapitre=chapitre, lang=lang)
    if not pool:
        return None
    chooser = rng or random
    return chooser.choice(pool)
