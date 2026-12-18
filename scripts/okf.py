"""Shared frontmatter and retrieval rules for Cast42's OKF bundle."""
from __future__ import annotations

import re
from collections.abc import Mapping
from datetime import date, datetime
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml


class CoreLoader(yaml.SafeLoader):
    """Use YAML 1.2 core scalar resolution instead of PyYAML's 1.1 defaults."""

    yaml_implicit_resolvers = {}

    def construct_mapping(self, node, deep=False):
        if isinstance(node, yaml.MappingNode):
            seen = set()
            for key, _ in node.value:
                value = self.construct_object(key, deep=deep)
                if not isinstance(value, (str, int, float, bool, type(None))):
                    raise yaml.YAMLError("expected scalar mapping key")
                if value in seen:
                    raise yaml.YAMLError(f"duplicate key {value!r} at line {key.start_mark.line + 1}")
                seen.add(value)
        return super().construct_mapping(node, deep)


for kind, pattern in {
    "null": r"~|null|Null|NULL|",
    "bool": r"true|True|TRUE|false|False|FALSE",
    "int": r"[-+]?[0-9]+|0o[0-7]+|0x[0-9a-fA-F]+",
    "float": r"[-+]?(?:(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][-+]?[0-9]+)?|\.(?:inf|Inf|INF))|\.(?:nan|NaN|NAN)",
}.items():
    CoreLoader.add_implicit_resolver("tag:yaml.org,2002:" + kind, re.compile(f"^(?:{pattern})$"), None)


def core_integer(loader, node):
    value = loader.construct_scalar(node)
    try:
        return int(value, 0 if value.startswith(("0x", "0o")) else 10)
    except ValueError as exc:
        raise yaml.YAMLError(str(exc)) from exc


CoreLoader.add_constructor("tag:yaml.org,2002:int", core_integer)
RESERVED = {"index.md", "log.md"}


def frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return None, None
    try:
        end = lines.index("---", 1)
    except ValueError:
        return None, "frontmatter is not closed with ---"
    return "\n".join(lines[1:end]), None


def read_metadata(path):
    raw, error = frontmatter(path.read_text(encoding="utf-8"))
    if error:
        raise ValueError(error)
    if raw is None:
        return None
    try:
        data = yaml.load(raw, Loader=CoreLoader)
    except (yaml.YAMLError, ValueError, OverflowError) as exc:
        raise ValueError(f"invalid YAML: {exc}") from exc
    if not isinstance(data, Mapping):
        raise ValueError("frontmatter must parse to a mapping")
    return data


def present(value):
    return value not in (None, "", [])


def items(value):
    if not present(value):
        return []
    return value if isinstance(value, list) else [value]


def instant(value):
    """Return an aware instant, or None for an invalid OKF timestamp."""
    if isinstance(value, date):
        value = value.isoformat()
    if not isinstance(value, str):
        return None
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value):
        value += "T00:00:00Z"
    if not re.fullmatch(r"\d{4}-\d\d-\d\d[Tt ]\d\d:[0-5]\d:[0-5]\d(?:\.\d+)?(?:[Zz]|[+-](?:[01]\d|2[0-3]):[0-5]\d)", value):
        return None
    try:
        return datetime.fromisoformat(value.upper().replace("Z", "+00:00"))
    except ValueError:
        return None


def actor(value):
    return isinstance(value, str) and bool(re.fullmatch(
        r"(?:[a-zA-Z][a-zA-Z0-9+.-]*:\S+|[^\s/:]+/\S+)", value))


def trust(metadata):
    generated = metadata.get("generated")
    changed = instant(generated.get("at")) if isinstance(generated, Mapping) else None
    tier = "unverified"
    previous = 0
    for event in items(metadata.get("verified")):
        if not isinstance(event, Mapping) or not actor(event.get("by")):
            continue
        checked = instant(event.get("at"))
        if checked is None or (present(generated) and changed is None):
            continue
        if changed and checked < changed:
            previous += 1
        elif event["by"].startswith("human:"):
            tier = "human-reviewed"
        elif tier == "unverified":
            tier = "machine-confirmed"
    return tier, previous


def status(metadata):
    value = metadata.get("status")
    return value if present(value) else "stable"


def fresh(metadata, now):
    value = metadata.get("stale_after")
    deadline = instant(value)
    return not present(value) or (deadline is not None and now < deadline)


def inside(path, bundle):
    try:
        resolved = path.resolve()
        return resolved.is_relative_to(bundle.resolve()) and not any(
            part.startswith(".") for part in resolved.relative_to(bundle.resolve()).parts)
    except (OSError, RuntimeError, ValueError):
        return False


def files(bundle):
    return sorted(p for p in bundle.rglob("*.md") if inside(p, bundle) and p.is_file())


def target(path, raw, bundle):
    """Resolve local URI references. Never return an external path."""
    if not isinstance(raw, str) or not raw.strip():
        return None
    try:
        uri = urlsplit(raw)
        if uri.scheme or uri.netloc:
            return None
        name = unquote(uri.path)
        dest = (bundle / name.lstrip("/") if name.startswith("/") else path.parent / name) if name else path
        return dest.resolve() if inside(dest, bundle) else None
    except (ValueError, RuntimeError, OSError):
        return None


def exists(dest, bundle):
    """Check exact spelling even on case-insensitive filesystems."""
    root = bundle.resolve()
    if not dest.exists():
        return False
    while dest != root:
        if dest.parent == dest or not any(p.name == dest.name for p in dest.parent.iterdir()):
            return False
        dest = dest.parent
    return True


def replacement(path, metadata, bundle):
    dest = target(path, metadata.get("superseded_by"), bundle)
    if dest and dest.suffix == ".md" and dest.name not in RESERVED and dest.is_file() and exists(dest, bundle):
        return dest
    return None
