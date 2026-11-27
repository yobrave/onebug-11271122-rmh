# rmh human-review desk - u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209
# round 1127-1122: the rating line, gated, then staged for scoring.
import json, os, sys

REVIEW_CAP = 240
FRONT = os.path.dirname(os.path.abspath(__file__))
REGISTRY = {"stage": "intake"}


def intake():
    with open(os.path.join(FRONT, "entry.txt"), encoding="utf-8") as fh:
        return fh.read().strip()


def gate(t):
    REGISTRY["stage"] = "gate"
    if not t:
        return "no review filed"
    if len(t) > REVIEW_CAP:
        return "review %d over %d" % (len(t), REVIEW_CAP)
    return None


def outbox(t):
    REGISTRY["stage"] = "outbox"
    box = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(box, exist_ok=True)
    post = os.path.join(box, "entry.txt")
    with open(post, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(t + "\n")
    return post


def main():
    t = intake()
    fault = gate(t)
    if fault:
        REGISTRY["fault"] = fault
        print(json.dumps({"ok": False, "registry": REGISTRY}))
        return 1
    post = outbox(t)
    print(json.dumps({"ok": True, "post": post, "registry": REGISTRY,
                      "chars": len(t), "round": "1127-1122", "kind": "human review",
                      "bounty": "u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209"}))
    return 0


sys.exit(main())
