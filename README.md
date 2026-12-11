# Memory Snapshot Diff

Compare two agent memory or settings snapshots before shipping a change. The report lists added, removed, and changed top-level keys while omitting their values. Review key names before sharing the report.

Clone the repository and run with Python 3.10 or later. No dependencies are needed.

    python -B memory_diff.py before.json after.json

The example reports `locale` added, `legacy` removed, and `theme` changed. Both inputs must be UTF-8 JSON objects. Nested objects are compared without regard to field order. Array order matters.

Use `--check` for exit status 1 if the snapshots differ. Invalid inputs exit with status 2. Run tests with `python -B -m unittest -v`.
