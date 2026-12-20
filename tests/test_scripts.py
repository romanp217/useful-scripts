import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from backup import backup_folder  # noqa: E402
from download_images import filename_for, read_urls  # noqa: E402
from rename_files import rename_files  # noqa: E402


def test_backup_copies_folder(tmp_path):
    source = tmp_path / "docs"
    source.mkdir()
    (source / "a.txt").write_text("hello")
    target = backup_folder(source, tmp_path)
    assert (target / "a.txt").read_text() == "hello"


def test_rename_adds_prefix_once(tmp_path):
    (tmp_path / "a.txt").write_text("")
    rename_files(tmp_path, "new_")
    rename_files(tmp_path, "new_")
    assert [p.name for p in tmp_path.iterdir()] == ["new_a.txt"]


def test_rename_dry_run_changes_nothing(tmp_path):
    (tmp_path / "a.txt").write_text("")
    assert len(rename_files(tmp_path, "x_", dry_run=True)) == 1
    assert (tmp_path / "a.txt").exists()


def test_filename_for_handles_query_strings_and_unknown_types():
    assert filename_for("https://example.com/cat.PNG?size=large", 1) == "image_1.png"
    assert filename_for("https://example.com/photo", 2) == "image_2.jpg"


def test_read_urls_skips_blank_lines_and_comments(tmp_path):
    urls_file = tmp_path / "urls.txt"
    urls_file.write_text("# images\nhttps://a.com/1.png\n\nhttps://a.com/2.png\n")
    assert read_urls(urls_file) == ["https://a.com/1.png", "https://a.com/2.png"]
