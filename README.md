# Natural Language File Renamer (`nlrename`)

A CLI tool to rename files using natural language commands.

## Features
- Rename files using natural language (e.g., `nlrename "all PDFs to lowercase"`).
- Support for regex, date patterns, and bulk operations.
- Flags: `--dry-run`, `--recursive`, `--force`.

## Installation
```bash
pip install click python-dateutil regex
```

## Usage
```bash
# Rename all PDFs to lowercase
echo "test1.PDF" > test1.PDF
echo "test2.PDF" > test2.PDF
nlrename "all PDFs to lowercase"

# Rename *.txt to *.md (dry run)
nlrename "rename *.txt to *.md" --dry-run

# Prepend '2026-' to all files
nlrename "prepend '2026-' to all files"
```

## Examples
| Command | Description |
|---------|-------------|
| `nlrename "all PDFs to lowercase"` | Rename all PDFs to lowercase |
| `nlrename "rename *.txt to *.md"` | Rename all `.txt` files to `.md` |
| `nlrename "prepend '2026-' to all files"` | Prepend `2026-` to all filenames |
| `nlrename "append '-backup' to all files"` | Append `-backup` to all filenames |

## Limitations
- Natural language parsing is rule-based and may not handle all edge cases.
- Regex patterns must be valid Python regex.

## License
MIT