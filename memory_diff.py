"""Compare JSON object snapshots by top-level key."""
import argparse
import json
from pathlib import Path


def compare(before, after):
    if not isinstance(before, dict) or not isinstance(after, dict):
        raise ValueError("each snapshot must be a JSON object")
    return {
        "added": sorted(after.keys() - before.keys()),
        "removed": sorted(before.keys() - after.keys()),
        "changed": sorted(key for key in before.keys() & after.keys()
                          if json.dumps(before[key], sort_keys=True) !=
                          json.dumps(after[key], sort_keys=True)),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--check", action="store_true", help="exit 1 when differences exist")
    args = parser.parse_args()
    try:
        report = compare(*(json.loads(path.read_text(encoding="utf-8-sig"))
                           for path in (args.before, args.after)))
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return int(args.check and any(report.values()))


if __name__ == "__main__":
    raise SystemExit(main())
