#!/bin/sh
'''exec' uv run --project "$(dirname -- "$0")" python -- "$0" "$@"
'''
"""Smoke-test docling DocumentConverter on a local PDF."""

from pathlib import Path

from docling.document_converter import DocumentConverter

# Small local PDF already in the workspace (research sources).
SOURCE = Path(
    __file__
).resolve().parents[1] / (
    "arxiv-papers/pdfs/Artificial Intelligence/2607.15270.pdf"
)


def main() -> None:
    source = SOURCE
    if not source.is_file():
        raise SystemExit(f"missing local file: {source}")
    converter = DocumentConverter()
    result = converter.convert(str(source))
    print(result.document.export_to_markdown())


if __name__ == "__main__":
    main()
