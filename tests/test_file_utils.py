"""Tests for src/file_utils.py."""

import json
import os
import tempfile

import pytest

from src.file_utils import (
    ensure_directory,
    file_extension,
    file_size,
    list_files,
    read_csv,
    read_json,
    read_text,
    write_csv,
    write_json,
    write_text,
)


@pytest.fixture
def tmp_dir():
    with tempfile.TemporaryDirectory() as d:
        yield d


class TestReadWriteText:
    def test_round_trip(self, tmp_dir):
        path = os.path.join(tmp_dir, "test.txt")
        write_text(path, "hello world")
        assert read_text(path) == "hello world"

    def test_unicode(self, tmp_dir):
        path = os.path.join(tmp_dir, "unicode.txt")
        content = "Caf\u00e9 \u2603 \u2764"
        write_text(path, content)
        assert read_text(path) == content

    def test_read_nonexistent_raises(self):
        with pytest.raises(FileNotFoundError):
            read_text("/tmp/nonexistent_file_12345.txt")


class TestReadWriteJson:
    def test_round_trip(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.json")
        data = {"name": "Alice", "age": 30, "scores": [95, 87, 91]}
        write_json(path, data)
        assert read_json(path) == data

    def test_indent(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.json")
        write_json(path, {"a": 1}, indent=4)
        raw = read_text(path)
        assert "    " in raw

    def test_invalid_json_raises(self, tmp_dir):
        path = os.path.join(tmp_dir, "bad.json")
        write_text(path, "not json")
        with pytest.raises(json.JSONDecodeError):
            read_json(path)


class TestReadWriteCsv:
    def test_round_trip(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.csv")
        data = [
            {"name": "Alice", "age": "30"},
            {"name": "Bob", "age": "25"},
        ]
        write_csv(path, data)
        result = read_csv(path)
        assert len(result) == 2
        assert result[0]["name"] == "Alice"
        assert result[1]["age"] == "25"

    def test_write_empty(self, tmp_dir):
        path = os.path.join(tmp_dir, "empty.csv")
        write_csv(path, [])
        assert not os.path.exists(path)

    def test_custom_fieldnames(self, tmp_dir):
        path = os.path.join(tmp_dir, "data.csv")
        data = [{"name": "Alice", "age": "30", "city": "NYC"}]
        write_csv(path, data, fieldnames=["name", "age"])
        result = read_csv(path)
        assert list(result[0].keys()) == ["name", "age"]


class TestEnsureDirectory:
    def test_creates_directory(self, tmp_dir):
        path = os.path.join(tmp_dir, "a", "b", "c")
        result = ensure_directory(path)
        assert os.path.isdir(path)
        assert result == path

    def test_existing_directory(self, tmp_dir):
        result = ensure_directory(tmp_dir)
        assert result == tmp_dir


class TestFileExtension:
    def test_py(self):
        assert file_extension("script.py") == ".py"

    def test_tar_gz(self):
        assert file_extension("archive.tar.gz") == ".gz"

    def test_no_extension(self):
        assert file_extension("Makefile") == ""

    def test_hidden_file(self):
        assert file_extension(".gitignore") == ""

    def test_uppercase(self):
        assert file_extension("image.PNG") == ".png"


class TestFileSize:
    def test_basic(self, tmp_dir):
        path = os.path.join(tmp_dir, "test.txt")
        content = "hello"
        write_text(path, content)
        assert file_size(path) == len(content.encode("utf-8"))

    def test_nonexistent_raises(self):
        with pytest.raises(OSError):
            file_size("/tmp/nonexistent_file_12345.txt")


class TestListFiles:
    def test_basic(self, tmp_dir):
        write_text(os.path.join(tmp_dir, "a.txt"), "")
        write_text(os.path.join(tmp_dir, "b.py"), "")
        files = list_files(tmp_dir)
        assert len(files) == 2

    def test_filter_extension(self, tmp_dir):
        write_text(os.path.join(tmp_dir, "a.txt"), "")
        write_text(os.path.join(tmp_dir, "b.py"), "")
        files = list_files(tmp_dir, extension=".txt")
        assert len(files) == 1
        assert files[0].endswith("a.txt")

    def test_nonexistent_dir_raises(self):
        with pytest.raises(FileNotFoundError):
            list_files("/tmp/nonexistent_dir_12345")

    def test_sorted_output(self, tmp_dir):
        write_text(os.path.join(tmp_dir, "c.txt"), "")
        write_text(os.path.join(tmp_dir, "a.txt"), "")
        write_text(os.path.join(tmp_dir, "b.txt"), "")
        files = list_files(tmp_dir)
        basenames = [os.path.basename(f) for f in files]
        assert basenames == ["a.txt", "b.txt", "c.txt"]

    def test_ignores_directories(self, tmp_dir):
        os.makedirs(os.path.join(tmp_dir, "subdir"))
        write_text(os.path.join(tmp_dir, "file.txt"), "")
        files = list_files(tmp_dir)
        assert len(files) == 1
