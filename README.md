# Useful Scripts

[![CI](https://github.com/romanp217/useful-scripts/actions/workflows/ci.yml/badge.svg)](https://github.com/romanp217/useful-scripts/actions/workflows/ci.yml)

Small Python command-line tools for everyday file chores. Each script has `--help`,
clear error messages and a non-zero exit code on failure, so they can be used in other scripts.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Scripts

| Script | What it does | Example |
|---|---|---|
| `backup.py` | Copies a folder to a timestamped backup | `python backup.py ~/Documents ~/Backups` |
| `rename_files.py` | Adds a prefix to every file in a folder (with `--dry-run`) | `python rename_files.py photos --prefix 2026_ --dry-run` |
| `download_images.py` | Downloads images from a list of URLs | `python download_images.py urls.txt images/` |

## Tests

```bash
pip install pytest
pytest
```

## License

[MIT](LICENSE)
