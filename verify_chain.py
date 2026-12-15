"""Recompute the BETA hash chain from events.jsonl.

Usage:  python verify_chain.py events.jsonl
Each event: hash = sha256(prev_hash + canonical JSON of {signal_id, event, utc_ts, data}).
If any past event was edited, removed or reordered, the chain breaks and this script says where.
"""
import hashlib
import json
import sys


def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def main(path):
    prev, n = "0" * 64, 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            n += 1
            ev = json.loads(line)
            if ev["prev_hash"] != prev:
                print(f"BROKEN at event {n}: prev_hash mismatch")
                return 1
            body = canonical({"signal_id": ev["signal_id"], "event": ev["event"], "utc_ts": ev["utc_ts"],
                              "data": ev["data"]})
            h = hashlib.sha256((prev + body).encode("utf-8")).hexdigest()
            if h != ev["hash"]:
                print(f"BROKEN at event {n} ({ev['signal_id']} {ev['event']}): content changed")
                return 1
            prev = h
    print(f"OK: {n} events, chain intact. Last hash: {prev}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "events.jsonl"))
