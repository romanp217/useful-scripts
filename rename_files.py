"""Add a prefix to every file name in a folder."""

import argparse
import sys
from pathlib import Path


def rename_files(folder: Path, prefix: str, dry_run: bool = False) -> list[tuple[Path, Path]]:
    renamed = []
    for path in sorted(Path(folder).iterdir()):
        if path.is_file() and not path.name.startswith(prefix):
            new_path = path.with_name(prefix + path.name)
            if new_path.exists():
                continue
            if not dry_run:
                path.rename(new_path)
            renamed.append((path, new_path))
    return renamed


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--prefix", default="new_", help="prefix to add (default: new_)")
    parser.add_argument("--dry-run", action="store_true", help="show what would change without renaming")
    args = parser.parse_args(argv)
    if not args.folder.is_dir():
        print(f"Folder '{args.folder}' does not exist", file=sys.stderr)
        return 1
    for old, new in rename_files(args.folder, args.prefix, args.dry_run):
        print(f"{'Would rename' if args.dry_run else 'Renamed'}: {old.name} -> {new.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
