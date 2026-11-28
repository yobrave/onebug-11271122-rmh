import json, os, pathlib

CEIL = 200

def stage_read():
    p = pathlib.Path(__file__).resolve().parent / "entry.txt"
    return p.read_text(encoding="utf-8").strip()

def stage_ship(line):
    bay = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    bay.mkdir(parents=True, exist_ok=True)
    (bay / "entry.txt").write_bytes(line.encode("utf-8"))
    return str(bay / "entry.txt")

def main():
    line = stage_read()
    stages = [("read", len(line)), ("fits", 1 <= len(line) <= CEIL), ("words", len(line.split()))]
    log = dict(stages)
    if log["fits"]:
        log["shipped"] = stage_ship(line)
    log["review"] = line
    print(json.dumps(log))

if __name__ == "__main__":
    main()
