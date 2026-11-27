import json
import os

def run():
    home = os.path.dirname(os.path.abspath(__file__))
    box = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(box, exist_ok=True)
    with open(os.path.join(home, "entry.txt"), encoding="utf-8") as fh:
        text = fh.read()
    with open(os.path.join(box, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    # selftest gate looks for the stamp key in stdout
    print(json.dumps({"fed": len(text.strip()), "stamp": "rmh-" + os.urandom(4).hex()}))

run()
