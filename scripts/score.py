"""Score locked decision labels, one JSON object per planned attempt."""
import argparse
import json
from pathlib import Path


def unique(pairs):
    result = {}
    for name, value in pairs:
        if name in result:
            raise ValueError(f"duplicate ID: {name}")
        result[name] = value
    return result


def labels(raw):
    data = json.loads(raw, object_pairs_hook=unique)
    if not isinstance(data, dict) or any(
        not k.strip() or not isinstance(v, str) or not v.strip()
        for k, v in data.items()
    ):
        raise ValueError("expected an object with nonempty IDs and string labels")
    return data


def evaluate(key, rows, attempts):
    if not key or attempts < 1 or len(rows) != attempts:
        raise ValueError("empty key or incorrect attempt count")
    misses = []
    for i, row in enumerate(rows, 1):
        extra = row.keys() - key.keys()
        if extra:
            raise ValueError(f"unknown IDs in attempt {i}: {sorted(extra)}")
        misses.append([k for k, v in key.items() if row.get(k) != v])
    failed = [set(m) for m in misses]
    return {
        "decisions": len(key),
        "attempts": attempts,
        "first_correct": len(key) - len(failed[0]),
        "ever_correct": len(key) - len(set.intersection(*failed)),
        "always_correct": len(key) - len(set.union(*failed)),
        "perfect_attempts": misses.count([]),
        "misses_by_attempt": misses,
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("key", type=Path)
    cli.add_argument("runs", type=Path)
    cli.add_argument("--attempts", required=True, type=int)
    args = cli.parse_args()
    try:
        key = labels(args.key.read_text(encoding="utf-8-sig"))
        rows = [labels(s) for s in args.runs.read_text(encoding="utf-8-sig").splitlines()]
        result = evaluate(key, rows, args.attempts)
    except (ValueError, OSError) as error:
        cli.error(str(error))
    print(json.dumps(result, indent=2))
    return int(result["always_correct"] != len(key))


if __name__ == "__main__":
    raise SystemExit(main())
