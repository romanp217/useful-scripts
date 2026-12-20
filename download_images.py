"""Download images from a text file containing one URL per line."""

import argparse
import sys
from pathlib import Path
from urllib.parse import urlparse

import requests

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"}


def filename_for(url: str, index: int) -> str:
    suffix = Path(urlparse(url).path).suffix.lower()
    return f"image_{index}{suffix if suffix in IMAGE_EXTENSIONS else '.jpg'}"


def read_urls(urls_file: Path) -> list[str]:
    lines = Path(urls_file).read_text(encoding="utf-8").splitlines()
    return [line.strip() for line in lines if line.strip() and not line.startswith("#")]


def download_images(urls: list[str], output_folder: Path, timeout: float = 10) -> int:
    output_folder = Path(output_folder)
    output_folder.mkdir(parents=True, exist_ok=True)
    downloaded = 0
    with requests.Session() as session:
        for index, url in enumerate(urls, 1):
            try:
                response = session.get(url, timeout=timeout)
                response.raise_for_status()
            except requests.RequestException as error:
                print(f"Failed: {url} ({error})", file=sys.stderr)
                continue
            target = output_folder / filename_for(url, index)
            target.write_bytes(response.content)
            downloaded += 1
            print(f"Saved {target.name}")
    return downloaded


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("urls_file", type=Path, help="text file with one image URL per line")
    parser.add_argument("output_folder", type=Path)
    args = parser.parse_args(argv)
    urls = read_urls(args.urls_file)
    count = download_images(urls, args.output_folder)
    print(f"Downloaded {count} of {len(urls)} images")
    return 0 if count == len(urls) else 1


if __name__ == "__main__":
    sys.exit(main())
