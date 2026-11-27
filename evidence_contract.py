"""Validate a synthetic review receipt without network or model access."""

from __future__ import annotations

import re
from typing import Final

FROZEN: Final = (
    ("shape-review", "dummy_record.txt:1", "The record has the expected shape."),
    ("label-review", "dummy_record.txt:2", "The label is present."),
)
LINE = re.compile(r"([a-z-]+) \| ([a-z_]+\.txt:[1-9][0-9]*) \| ([^\n]+)")


def verify(receipt: str) -> bool:
    """Require each fixed claim exactly once; reject unsupported evidence."""
    parsed = [LINE.fullmatch(line) for line in receipt.splitlines()]
    if not parsed or any(row is None for row in parsed):
        return False
    evidence = [row.groups() for row in parsed if row is not None]
    return len(evidence) == len(set(evidence)) and set(evidence) == set(FROZEN)
