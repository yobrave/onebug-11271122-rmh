# rmh r3 — review gate, generator + filter style
import json
import os
from pathlib import Path

TOP = 200
FLOOR = 1


def review_lines():
    base = Path(__file__).resolve().parent
    yield (base / "entry.txt").read_text(encoding="utf-8").strip()


def stars(review):
    span = FLOOR <= len(review) <= TOP
    return {"head": review[:48], "length": len(review), "publishable": span}


def persist(review):
    outbox = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    outbox.mkdir(parents=True, exist_ok=True)
    (outbox / "entry.txt").write_text(review, encoding="utf-8")


def main():
    for r in review_lines():
        persist(r)
        print(json.dumps(stars(r)))
        break


if __name__ == "__main__":
    main()
