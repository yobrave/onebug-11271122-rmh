# rmh review pipeline r45 — static desk service style
import hashlib
import json
import os
from pathlib import Path


class Desk:
    @staticmethod
    def file(feed: str, area: Path) -> str:
        area.mkdir(parents=True, exist_ok=True)
        (area / "entry.txt").write_text(feed, encoding="utf-8")
        return hashlib.sha224(feed.encode("utf-8")).hexdigest()[:12]


if __name__ == "__main__":
    feed = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8")
    mark = Desk.file(feed, Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"))
    print(json.dumps({"stamp": mark, "fed": len(feed)}))
