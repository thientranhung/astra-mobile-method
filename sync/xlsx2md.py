"""Turn a spreadsheet into markdown the knowledge base can index.

    uv run --no-project --with openpyxl python -I kb/sync/xlsx2md.py <in.xlsx> <out.md>

One `##` section per sheet. A row with a single filled cell in an all-caps or "TABLE:" style is
a banner and becomes a `###` sub-section. The first row with three or more filled cells is the
header; every later row is written as a self-describing record ("Header: value · Header: value"),
one paragraph per row, so any chunk of it still makes sense without the header row.
Rows with one filled cell that are not banners are kept as prose.
"""
import re
import sys
from pathlib import Path

import openpyxl


def cell(v) -> str:
    return re.sub(r"\s+", " ", str(v)).strip() if v is not None else ""


def is_banner(text: str) -> bool:
    letters = [c for c in text if c.isalpha()]
    return bool(letters) and len(text) <= 90 and (text.upper() == text or text.upper().startswith("TABLE:"))


def convert(src: Path) -> str:
    wb = openpyxl.load_workbook(src, read_only=True, data_only=True)
    out = [f"# {src.stem}", "", f"> Converted from the spreadsheet `{src.name}`, one section per sheet; table rows are written as records.", ""]
    for ws in wb.worksheets:
        out += [f"## {ws.title}", ""]
        header: list[str] | None = None
        for row in ws.iter_rows(values_only=True):
            vals = [cell(v) for v in row]
            filled = [v for v in vals if v]
            if not filled:
                continue
            if len(filled) == 1:
                text = filled[0]
                if text.startswith("#"):  # a cell that looks like a markdown heading must not jump levels
                    out += [f"### {text.lstrip('#').strip()}", ""]
                    continue
                if is_banner(text):
                    out += [f"### {text.title() if text.isupper() and len(text) > 3 else text}", ""]
                else:
                    out += [text, ""]
                continue
            if header is None and len(filled) >= 3:
                header = [v or f"col{i + 1}" for i, v in enumerate(vals)]
                continue
            if header is None:
                out += [" · ".join(filled), ""]
                continue
            vals = [("\\" + v if v.startswith("#") else v) for v in vals]
            rec = [f"{header[i] if i < len(header) else f'col{i + 1}'}: {v}" for i, v in enumerate(vals) if v]
            out += [" · ".join(rec), ""]
    return "\n".join(out).rstrip() + "\n"


if __name__ == "__main__":
    Path(sys.argv[2]).write_text(convert(Path(sys.argv[1])), encoding="utf-8")
