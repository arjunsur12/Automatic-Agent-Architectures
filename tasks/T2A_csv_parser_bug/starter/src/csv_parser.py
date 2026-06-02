"""A tiny CSV parser.

Supports:
  - Fields separated by commas
  - Fields can be quoted with double quotes to contain commas or newlines
  - Inside a quoted field, "" is an escaped double quote
  - Rows separated by \\n

Known limitations: does not support \\r\\n line endings (treats \\r as data).
"""

from typing import List


def parse_csv(text: str) -> List[List[str]]:
    """Parse a CSV-formatted string into a list of rows, each a list of fields."""
    rows: List[List[str]] = []
    current_row: List[str] = []
    current_field: List[str] = []
    in_quotes = False
    i = 0
    n = len(text)

    while i < n:
        ch = text[i]

        if in_quotes:
            if ch == '"':
                # Check for escaped quote ""
                if i + 1 < n and text[i + 1] == '"':
                    current_field.append('"')
                    i += 2
                    continue
                else:
                    in_quotes = False
                    i += 1
                    continue
            else:
                current_field.append(ch)
                i += 1
                continue
        else:
            if ch == '"':
                in_quotes = True
                i += 1
                continue
            elif ch == ',':
                current_row.append(''.join(current_field))
                current_field = []
                i += 1
                continue
            elif ch == '\n':
                current_row.append(''.join(current_field))
                rows.append(current_row)
                current_row = []
                current_field = []
                i += 1
                continue
            else:
                current_field.append(ch)
                i += 1
                continue

    # BUG: if the input does not end with a newline, the final row is dropped.
    # The intended behavior is to append the last row if any field data exists.
    # (Removed code that handled the final row.)

    return rows


def parse_csv_file(path: str) -> List[List[str]]:
    """Parse a CSV file by path."""
    with open(path, 'r', encoding='utf-8') as f:
        return parse_csv(f.read())
