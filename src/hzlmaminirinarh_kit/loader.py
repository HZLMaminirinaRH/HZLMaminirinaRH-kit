import json
from pathlib import Path
from typing import Any


def _normalize_entry(entry: dict[str, Any], chapitre: Any = None, chapitre_titre: str = "", lang: str | None = None) -> dict[str, Any]:
    paras = entry.get("paragraphes")
    if isinstance(paras, list):
        clean_paras = [str(p).strip() for p in paras if str(p).strip()]
        texte = "\n".join(clean_paras)
    else:
        raw_text = str(entry.get("texte") or entry.get("text") or "").strip()
        clean_paras = [raw_text] if raw_text else []
        texte = raw_text
    return {
        "chapitre": entry.get("chapitre", chapitre),
        "chapitre_titre": str(entry.get("chapitre_titre", chapitre_titre) or ""),
        "numero": str(entry.get("numero", entry.get("ref", ""))).strip(),
        "paragraphes": clean_paras,
        "texte": texte,
        "lang": entry.get("lang", lang),
    }


def load_corpus(path: str | Path, lang: str | None = None) -> list[dict[str, Any]]:
    p = Path(path)
    raw = p.read_text(encoding="utf-8")
    if p.suffix.lower() == ".jsonl":
        items = [json.loads(line) for line in raw.splitlines() if line.strip()]
        return [_normalize_entry(it, lang=lang) for it in items]

    data = json.loads(raw)
    if isinstance(data, dict) and isinstance(data.get("chapitres"), list):
        out: list[dict[str, Any]] = []
        for ch in data["chapitres"]:
            ch_num = ch.get("numero")
            ch_title = str(ch.get("titre") or "")
            for ent in ch.get("entrees") or []:
                out.append(_normalize_entry(ent, chapitre=ch_num, chapitre_titre=ch_title, lang=lang))
        return out
    if isinstance(data, list):
        return [_normalize_entry(it, lang=lang) for it in data]
    raise ValueError("Format de corpus non reconnu (attendu: chapitres/entrees, liste JSON ou JSONL).")
