#!/usr/bin/env python3
"""List OKF concepts as JSON Lines, optionally narrowing a search result to current notes."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

if __package__:
    from . import okf
else:
    import okf

BUNDLE = Path(__file__).resolve().parents[1] / "topics"


def retrieve(bundle, paths, *, current=False, verified=False, fresh=False, now=None):
    now = now or datetime.now(timezone.utc)
    emitted = set()
    for path in paths:
        if not okf.inside(path, bundle) or path.suffix != ".md" or path.name in okf.RESERVED:
            raise ValueError(f"expected a concept inside topics/: {path}")
        path = path.resolve()
        seen = set()
        while True:
            if path in seen:
                raise ValueError(f"superseded_by cycle at {path}")
            seen.add(path)
            data = okf.read_metadata(path)
            if not data or not isinstance(data.get("type"), str) or not data["type"].strip():
                raise ValueError(f"invalid concept: {path}")
            state = okf.status(data)
            if not current or state != "deprecated" or not okf.present(data.get("superseded_by")):
                break
            dest = okf.replacement(path, data, bundle)
            if dest is None:
                raise ValueError(f"invalid superseded_by in {path}")
            path = dest
        if path in emitted or (current and state != "stable"):
            continue
        tier, previous = okf.trust(data)
        is_fresh = okf.fresh(data, now)
        if (verified and tier == "unverified") or (fresh and not is_fresh):
            continue
        emitted.add(path)
        yield {"path": path.relative_to(bundle.resolve().parent).as_posix(), "title": data.get("title"),
               "status": state, "trust": tier, "previous_checks": previous, "fresh": is_fresh,
               "superseded_by": data.get("superseded_by") if state == "deprecated" else None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", type=Path, nargs="*", help="concept files (default: entire bundle)")
    parser.add_argument("--current", action="store_true", help="follow replacements and return stable notes")
    parser.add_argument("--verified", action="store_true", help="require a current human or machine check")
    parser.add_argument("--fresh", action="store_true", help="exclude expired or invalid deadlines")
    args = parser.parse_args()
    paths = args.paths or (p for p in okf.files(BUNDLE) if p.name not in okf.RESERVED)
    try:
        for record in retrieve(BUNDLE, paths, current=args.current, verified=args.verified, fresh=args.fresh):
            print(json.dumps(record, ensure_ascii=False))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
