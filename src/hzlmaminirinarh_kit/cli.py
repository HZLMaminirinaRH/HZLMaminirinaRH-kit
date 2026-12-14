import sys
from .validate import validate_corpus


def main(argv: list[str] | None = None) -> int:
    args = argv if argv is not None else sys.argv[1:]
    if not args:
        print("Usage: corpus-check <fichier.json|jsonl> [...]", file=sys.stderr)
        return 2
    exit_code = 0
    for path in args:
        res = validate_corpus(path)
        status = "OK" if res["ok"] else "ERREUR"
        print(f"[{status}] {path}: {res['count']} extrait(s), {len(res['errors'])} erreur(s), {len(res['warnings'])} avertissement(s)")
        for w in res["warnings"]:
            print(f"  WARN: {w}")
        for e in res["errors"]:
            print(f"  ERR:  {e}")
        if not res["ok"]:
            exit_code = 1
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
