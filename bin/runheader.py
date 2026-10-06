"""Read a research run's README header (research/CONTRACT.md A2) and the group-folder Status rule.

The one place that parses the header: bin/check-run lints with `errors`, bin/run-index renders the values.
A field counts only as a plain `Key: value` line within the first HEADER_LINES lines.
"""

import re
from dataclasses import dataclass, field
from pathlib import Path

HEADER = ("Status", "Date", "Run by", "Contract", "Type")
GROUP_HEADER = ("Status",)
# Ordered least- to most-finished; `abandoned` is outside the order (CONTRACT.md Status values).
STATUSES = ("protocol", "wip", "review", "done", "abandoned")
HEADER_LINES = 15
# The value is one exact word; a note may follow after " — " or in parentheses.
STATUS_VALUE = re.compile(r"(\S+?)(?:\s+([—–(].*))?")
REVIEWED = re.compile(r"[^,]+, *\d{4}-\d\d-\d\d")


@dataclass
class Header:
    text: str | None  # whole README; None when there is no README.md
    status: str | None = None
    note: str = ""
    reviewed_by: str | None = None
    date: str | None = None
    run_by: str | None = None
    contract: str | None = None
    type: str | None = None
    errors: list[str] = field(default_factory=list)


def runs_in(folder: Path) -> list[Path]:
    return sorted(p for p in folder.glob("20*") if p.is_dir())


def is_group(folder: Path) -> bool:
    """A group folder holds two or more dated run folders."""
    return len(runs_in(folder)) >= 2


def group_status(statuses: list[str]) -> str:
    """Least-finished status, ignoring `abandoned`; `abandoned` if every run is."""
    live = [s for s in statuses if s != "abandoned"]
    return min(live, key=STATUSES.index) if live else "abandoned"


def read(folder: Path) -> Header:
    try:
        text = (folder / "README.md").read_text(errors="ignore")
    except FileNotFoundError:
        return Header(None, errors=["no README.md"])
    head = text.splitlines()[:HEADER_LINES]

    def value(key: str) -> str | None:
        return next((line[len(key) + 2 :].strip() for line in head if line.startswith(f"{key}: ")), None)

    contract = value("Contract")
    h = Header(
        text,
        date=value("Date"),
        run_by=value("Run by"),
        reviewed_by=value("Reviewed by"),
        contract=contract.split()[0] if contract else None,
        type=value("Type"),
    )
    for key in GROUP_HEADER if is_group(folder) else HEADER:
        if value(key) is not None:
            continue
        bold = any(line.startswith(f"**{key}:") or line.startswith(f"**{key}**:") for line in head)
        h.errors.append(f"header field must be plain '{key}: <value>', not bold" if bold else f"header field missing: {key}:")

    if (raw := value("Status")) is not None:
        m = STATUS_VALUE.fullmatch(raw)
        h.status = (m.group(1) if m else raw.split()[0]) if raw else None
        h.note = (m.group(2) or "") if m else ""
        if not m or h.status not in STATUSES:
            h.errors.append(f"unknown Status: {raw} (one of {', '.join(STATUSES)}; a note goes after ' — ')")
        elif h.status == "done" and not (h.reviewed_by and REVIEWED.match(h.reviewed_by)):
            h.errors.append("Status done needs 'Reviewed by: <who>, <YYYY-MM-DD>' (only the user sets done)")
    return h
