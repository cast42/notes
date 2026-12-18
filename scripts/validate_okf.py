#!/usr/bin/env python3
"""Validate the Open Knowledge Format bundle rooted at topics/.

Conformance errors fail the command. Optional metadata and missing local links
are reported as warnings so older notes can be repaired incrementally.
"""
from __future__ import annotations

import re
import sys
from collections.abc import Mapping
from pathlib import Path

if __package__:
    from . import okf
else:
    import okf

frontmatter = okf.frontmatter

ROOT = Path(__file__).resolve().parents[1]
BUNDLE = ROOT / "topics"
ROOT_INDEX = BUNDLE / "index.md"
RESERVED = okf.RESERVED
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SUPPORTED_VERSIONS = ("0.1", "0.2", "0.3")


def relative(path: Path) -> str:
    return path.resolve().relative_to(ROOT.resolve()).as_posix()


def metadata_warnings(metadata: Mapping) -> list[str]:
    warnings = []

    def timestamp(value, field):
        if okf.instant(value) is None:
            warnings.append(f"{field} should be a date or RFC 3339 datetime with an offset")

    def event(value, field):
        if not isinstance(value, Mapping):
            warnings.append(f"{field} should be a mapping")
            return
        if not okf.actor(value.get("by")):
            warnings.append(f"{field}.by should identify an actor")
        if field == "verified" or okf.present(value.get("at")):
            timestamp(value.get("at"), f"{field}.at")

    if okf.present(metadata.get("generated")):
        event(metadata["generated"], "generated")
    for value in okf.items(metadata.get("verified")):
        event(value, "verified")
    for index, source in enumerate(okf.items(metadata.get("sources"))):
        if (not isinstance(source, Mapping) or not isinstance(source.get("resource"), str)
                or not source["resource"].strip()):
            warnings.append(f"sources[{index}] should have a non-empty resource string")
            continue
        if okf.present(source.get("last_modified")):
            timestamp(source["last_modified"], f"sources[{index}].last_modified")
        if okf.present(source.get("author")) and not okf.actor(source["author"]):
            warnings.append(f"sources[{index}].author should identify an actor")
    if okf.status(metadata) not in ("draft", "stable", "deprecated"):
        warnings.append("status should be draft, stable, or deprecated")
    if okf.present(metadata.get("stale_after")):
        timestamp(metadata["stale_after"], "stale_after")
    return warnings


def validate_frontmatter(path, errors, warnings=None):
    label = relative(path)
    try:
        metadata = okf.read_metadata(path)
    except ValueError as exc:
        errors.append(f"{label}: {exc}")
        return
    if path == ROOT_INDEX:
        if metadata is None or metadata.get("okf_version") not in SUPPORTED_VERSIONS:
            errors.append(f"{label}: expected a quoted okf_version in {SUPPORTED_VERSIONS}")
        elif metadata["okf_version"] != "0.3" and len(metadata) != 1:
            errors.append(f"{label}: legacy index must contain only okf_version")
        elif warnings is not None:
            for field in ("title", "description", "license"):
                if okf.present(metadata.get(field)) and not isinstance(metadata[field], str):
                    warnings.append(f"{label}: {field} should be a string")
        return
    if path.name in RESERVED:
        if metadata is not None:
            errors.append(f"{label}: nested index/log files must not have frontmatter")
        return
    if metadata is None:
        errors.append(f"{label}: concept file requires YAML frontmatter")
        return
    concept_type = metadata.get("type")
    if not isinstance(concept_type, str) or not concept_type.strip():
        errors.append(f"{label}: concept frontmatter requires a non-empty string type")
    if warnings is not None:
        warnings.extend(f"{label}: {warning}" for warning in metadata_warnings(metadata))
        resources = [metadata, *okf.items(metadata.get("sources")),
                     metadata.get("executor"), metadata.get("attester")]
        refs = [entry.get("resource") for entry in resources if isinstance(entry, Mapping)]
        for raw in [*refs, metadata.get("computation")]:
            # Sources may also be prose scope descriptors.
            if isinstance(raw, str) and " " not in raw:
                dest = okf.target(path, raw, BUNDLE)
                if dest and not okf.exists(dest, BUNDLE):
                    warnings.append(f"{label}: missing local resource: {raw}")
        if okf.present(metadata.get("superseded_by")):
            if okf.status(metadata) != "deprecated":
                warnings.append(f"{label}: superseded_by requires deprecated status")
            elif okf.replacement(path, metadata, BUNDLE) in (None, path.resolve()):
                warnings.append(f"{label}: expected superseded_by to point to another concept")
    return metadata


def link_warnings(path: Path) -> list[str]:
    warnings: list[str] = []
    text = path.read_text(encoding="utf-8", errors="replace")
    for match in LINK_RE.finditer(text):
        raw = match.group(1).strip().strip("<>")
        if not raw or raw.startswith("#"):
            continue
        if " " in raw:
            raw = raw.split(" ", 1)[0]
        dest = okf.target(path, raw, BUNDLE)
        if dest and not okf.exists(dest, BUNDLE):
            warnings.append(f"{relative(path)}: relative link target not found: {raw}")
    return warnings


def main() -> int:
    if not BUNDLE.is_dir():
        print("error: topics/ bundle not found", file=sys.stderr)
        return 2

    files = okf.files(BUNDLE)
    errors: list[str] = []
    warnings: list[str] = []
    if ROOT_INDEX not in files:
        errors.append("topics/index.md: repository bundle requires a root index")
    replacements = {}
    for path in files:
        metadata = validate_frontmatter(path, errors, warnings)
        if metadata and okf.status(metadata) == "deprecated":
            dest = okf.replacement(path, metadata, BUNDLE)
            if dest and dest != path.resolve():
                replacements[path.resolve()] = dest
        warnings.extend(link_warnings(path))

    while replacements:
        path = next(iter(replacements))
        seen = set()
        while path in replacements:
            seen.add(path)
            path = replacements.pop(path)
            if path in seen:
                warnings.append(f"{relative(path)}: superseded_by cycle")
                break

    for warning in warnings:
        print(f"warning: {warning}")
    for error in errors:
        print(f"error: {error}", file=sys.stderr)

    concepts = sum(path.name not in RESERVED for path in files)
    if errors:
        print(
            f"FAIL: {len(errors)} conformance error(s), "
            f"{len(warnings)} warning(s) in {len(files)} Markdown files.",
            file=sys.stderr,
        )
        return 1

    print(
        f"OK: OKF bundle (supported versions: {', '.join(SUPPORTED_VERSIONS)}) "
        f"with {concepts} concept files and "
        f"{len(files) - concepts} reserved files; {len(warnings)} warning(s)."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
