import json
from pathlib import Path
from typing import Any
from .loader import load_corpus


def validate_corpus(path: str | Path) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    p = Path(path)
    if not p.exists():
        return {"ok": False, "count": 0, "errors": [f"Fichier introuvable: {p}"], "warnings": []}

    try:
        excerpts = load_corpus(p)
    except (UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        return {"ok": False, "count": 0, "errors": [str(exc)], "warnings": []}

    if not excerpts:
        errors.append("Corpus vide (0 extrait).")

    seen_refs: set[tuple[str, str]] = set()
    for idx, ex in enumerate(excerpts, start=1):
        num = ex.get("numero", "")
        chap = str(ex.get("chapitre") or "")
        txt = ex.get("texte", "")
        if not num:
            errors.append(f"Extrait #{idx}: 'numero' manquant ou vide.")
        if not txt:
            errors.append(f"Extrait #{idx} (§ {num or '?'}): texte/paragraphes vide(s).")
        if "�" in txt:
            errors.append(f"Extrait #{idx} (§ {num or '?'}): caractère corrompu U+FFFD détecté.")
        key = (chap, num)
        if num and key in seen_refs:
            warnings.append(f"Doublon potentiel: chapitre={chap or '-'}, numero={num}")
        seen_refs.add(key)

    return {"ok": len(errors) == 0, "count": len(excerpts), "errors": errors, "warnings": warnings}
