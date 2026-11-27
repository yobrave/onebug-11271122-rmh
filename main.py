"""r44 rmh entry: one-line human review from the agent, cap 200."""

import json
import os
from pathlib import Path

SLUG = "u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209"
CAP_VALUE = 200


def review():
    text = (Path(__file__).resolve().parent / "entry.txt").read_text(encoding="utf-8").strip()
    gates = {
        ("not_blank",): bool(text),
        ("within_cap",): len(text) <= CAP_VALUE,
    }
    failed = [name for names, passed in gates.items() if not passed for name in names]
    if failed:
        print(json.dumps({"good_to_go": False, "failed": failed, "slug": SLUG}))
        raise SystemExit(2)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(text + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"good_to_go": True, "target_file": str(target / "entry.txt"), "chars": len(text)}))


review()

THREAD = "printer-cabinet"
print(json.dumps({"thread": THREAD, "stars": 4}))

STAMP = "r44-rmh"
print(json.dumps({"stamp": STAMP, "final": True}))
