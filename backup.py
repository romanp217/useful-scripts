"""Create a timestamped copy of a folder."""

import argparse
import shutil
import sys
from datetime import datetime
from pathlib import Path


def backup_folder(source: Path, destination: Path) -> Path:
    source, destination = Path(source), Path(destination)
    if not source.is_dir():
        raise FileNotFoundError(f"Source folder '{source}' does not exist")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    target = destination / f"{source.name}_backup_{timestamp}"
    shutil.copytree(source, target)
    return target


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="folder to back up")
    parser.add_argument("destination", type=Path, help="folder to put the backup in")
    args = parser.parse_args(argv)
    try:
        target = backup_folder(args.source, args.destination)
    except FileNotFoundError as error:
        print(error, file=sys.stderr)
        return 1
    print(f"Backup created at {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
