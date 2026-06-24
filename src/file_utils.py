"""File and path utilities."""

import csv
import json
import logging
import os
from typing import Any, Dict, List, Optional

logger = logging.getLogger(__name__)


def read_text(filepath: str) -> str:
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def write_text(filepath: str, content: str) -> None:
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)


def read_json(filepath: str) -> Any:
    with open(filepath, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(
                f"Failed to parse JSON from '{filepath}': {e.msg}",
                e.doc,
                e.pos,
            ) from e


def write_json(filepath: str, data: Any, indent: int = 2) -> None:
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=indent)


def read_csv(filepath: str) -> List[Dict[str, str]]:
    with open(filepath, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader)


def write_csv(filepath: str, data: List[Dict[str, str]], fieldnames: Optional[List[str]] = None) -> None:
    if not data:
        logger.warning("write_csv called with empty data; no file written to '%s'", filepath)
        return
    if fieldnames is None:
        fieldnames = list(data[0].keys())
    with open(filepath, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(data)


def ensure_directory(path: str) -> str:
    os.makedirs(path, exist_ok=True)
    return path


def file_extension(filepath: str) -> str:
    _, ext = os.path.splitext(filepath)
    return ext.lower()


def file_size(filepath: str) -> int:
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Cannot get size of non-existent file: '{filepath}'")
    return os.path.getsize(filepath)


def list_files(directory: str, extension: Optional[str] = None) -> List[str]:
    if not os.path.isdir(directory):
        raise FileNotFoundError(f"Directory not found: '{directory}'")
    files = []
    for entry in os.listdir(directory):
        full_path = os.path.join(directory, entry)
        if os.path.isfile(full_path):
            if extension is None or full_path.endswith(extension):
                files.append(full_path)
    return sorted(files)
