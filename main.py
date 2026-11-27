import json
import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"
LIMIT = 200
FLOOR = 1
TAG = "rmh-review-1128-r3"


def stage():
    raw = SOURCE.read_bytes().decode("utf-8")
    line = raw.rstrip("\n")
    size = len(line)
    if line != line.strip():
        print(json.dumps({"note": "edge whitespace present", "tag": TAG}))
    if size < FLOOR:
        raise SystemExit("refused: empty entry")
    if size > LIMIT:
        raise SystemExit("refused: entry beyond limit")
    spot = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    spot.mkdir(parents=True, exist_ok=True)
    (spot / "entry.txt").write_bytes(line.encode("utf-8"))
    return {"verdict": "staged", "size": size, "tag": TAG, "at": str(spot)}


if __name__ == "__main__":
    print(json.dumps(stage()))
