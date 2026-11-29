import json
import os
import pathlib
import sys

SLUG = "u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209"
CEILING = 200
PAYLOAD_NAME = "entry.txt"


def stage(payload, target):
    target.mkdir(parents=True, exist_ok=True)
    dest = target / "entry.txt"
    dest.write_bytes(payload)
    return dest


here = pathlib.Path(__file__).resolve().parent
line = (here / PAYLOAD_NAME).read_bytes().decode("utf-8").strip()
sane = 0 < len(line) <= CEILING and line.strip() != "" and "\n" not in line and "\r" not in line

if not sane:
    print(json.dumps({"verdict": "reject", "slug": SLUG, "size": len(line)}))
    sys.exit(1)

saved = stage(line.encode("utf-8"), pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"))
print(json.dumps({"verdict": "accept", "slug": SLUG, "size": len(line), "staged": saved.name}))
