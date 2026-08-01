"""
File Organizer — sorts a messy folder into a clean structure by type and month.

Example output:
    Downloads/
    ├── Documents/
    │   └── 2026-08/
    │       └── report.pdf
    ├── Images/
    │   └── 2026-08/
    │       └── photo.jpg
    └── Unknown/
        └── weird_file.xyz

Usage:
    python file_organizer.py "C:\\Users\\you\\Downloads" [--dry-run]
    python file_organizer.py "C:\\Users\\you\\Downloads" --undo

Only files are moved. Folders are never moved, so the script is safe to re-run.
"""

import argparse
import os
import shutil
import sys
from datetime import datetime

CATEGORIES = {
    "Documents": {
        "pdf", "doc", "docx", "txt", "rtf", "xls", "xlsx", "csv",
        "ppt", "pptx", "odt", "md", "epub",
    },
    "Images": {
        "jpg", "jpeg", "png", "gif", "bmp", "svg", "webp", "heic", "tiff",
    },
    "Video": {"mp4", "mov", "avi", "mkv", "webm", "wmv"},
    "Audio": {"mp3", "wav", "flac", "aac", "ogg", "m4a"},
    "Archives": {"zip", "rar", "7z", "tar", "gz", "bz2", "xz"},
    "Code": {
        "py", "js", "ts", "html", "css", "json", "xml", "sql",
        "sh", "bat", "yml", "yaml", "go", "rb", "php", "c", "h", "java",
    },
    "Installers": {"exe", "msi", "dmg", "deb", "rpm", "apk"},
}

SORT_ORDER = list(CATEGORIES.keys()) + ["Unknown"]


def category_for(ext: str) -> str:
    for name, exts in CATEGORIES.items():
        if ext in exts:
            return name
    return "Unknown"


def month_folder(mtime: float) -> str:
    return datetime.fromtimestamp(mtime).strftime("%Y-%m")


def collect_files(root: str):
    for dirpath, _dirnames, filenames in os.walk(root):
        for name in filenames:
            full = os.path.join(dirpath, name)
            if os.path.isfile(full):
                yield full


def build_plan(root: str):
    plan = []
    for full in collect_files(root):
        ext = os.path.splitext(full)[1].lstrip(".").lower()
        cat = category_for(ext)
        mtime = os.path.getmtime(full)
        dest_dir = os.path.join(root, cat, month_folder(mtime))
        plan.append((full, dest_dir))
    return plan


def apply_plan(plan, root: str, dry_run: bool):
    moves = 0
    for src, dest_dir in plan:
        if os.path.dirname(src) == dest_dir:
            continue
        dest = os.path.join(dest_dir, os.path.basename(src))
        if not dry_run:
            os.makedirs(dest_dir, exist_ok=True)
            if os.path.exists(dest):
                stem, ext = os.path.splitext(os.path.basename(src))
                dest = os.path.join(dest_dir, f"{stem}_{moves}{ext}")
            shutil.move(src, dest)
        print(f"{'[dry-run] would move' if dry_run else '[moved]'} {src} -> {dest}")
        moves += 1
    return moves


def undo(root: str, dry_run: bool):
    reverted = 0
    for dirpath, _dirnames, filenames in os.walk(root):
        top = os.path.relpath(dirpath, root)
        if top in SORT_ORDER or (os.sep in top and top.split(os.sep)[0] in SORT_ORDER):
            continue
        for name in filenames:
            full = os.path.join(dirpath, name)
            dest = os.path.join(root, name)
            if not dry_run:
                if os.path.exists(dest):
                    dest = os.path.join(root, f"{name}_{reverted}")
                shutil.move(full, dest)
            print(f"{'[dry-run] would restore' if dry_run else '[restored]'} {full} -> {dest}")
            reverted += 1
    return reverted


def main():
    parser = argparse.ArgumentParser(description="Sort files into category/month folders.")
    parser.add_argument("path", help="Folder to organize")
    parser.add_argument("--dry-run", action="store_true", help="Preview without moving anything")
    parser.add_argument("--undo", action="store_true", help="Move files back to the top level")
    args = parser.parse_args()

    root = os.path.abspath(args.path)
    if not os.path.isdir(root):
        print(f"Error: {root} is not a directory", file=sys.stderr)
        sys.exit(1)

    if args.undo:
        count = undo(root, args.dry_run)
    else:
        count = apply_plan(build_plan(root), root, args.dry_run)

    mode = "dry-run" if args.dry_run else "done"
    print(f"Organization {mode}: {count} file(s) processed.")


if __name__ == "__main__":
    main()
