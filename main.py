import json
import os
import pathlib

CEILING = 200


def review_text():
    repo = pathlib.Path(__file__).resolve().parent
    return (repo / "entry.txt").read_text(encoding="utf-8").strip()


def deliver(text):
    folder = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_bytes(text.encode("utf-8"))
    return path


def audit(text):
    return {
        "chars": len(text),
        "details": len(text.split()),
        "fits": 0 < len(text) <= CEILING,
        "bytes": len(text.encode("utf-8")),
    }


text = review_text()
notes = audit(text)
path = deliver(text) if notes["fits"] else None
notes["review"] = text
notes["filed"] = str(path) if path else "not-filed"
print(json.dumps(notes, ensure_ascii=False))
