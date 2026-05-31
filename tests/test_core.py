from pathlib import Path

import pytest

from my_tesseract_ocr.core import OCRConfig, build_tesseract_command, collect_input_files, normalize_ocr_text


def test_normalize_ocr_text_removes_blank_lines() -> None:
    text = "hello  \n\nworld \r\n"
    assert normalize_ocr_text(text) == "hello\nworld"


def test_normalize_ocr_text_keeps_blank_lines_when_requested() -> None:
    text = "hello\n\nworld\n"
    assert normalize_ocr_text(text, keep_blank_lines=True) == "hello\n\nworld"


def test_collect_input_files_from_directory(tmp_path: Path) -> None:
    image = tmp_path / "a.png"
    other = tmp_path / "notes.txt"
    nested = tmp_path / "nested"
    nested.mkdir()
    second = nested / "b.jpg"
    image.write_bytes(b"png")
    other.write_text("skip", encoding="utf-8")
    second.write_bytes(b"jpg")

    files = collect_input_files(tmp_path)

    assert files == [image, second]


def test_collect_input_files_rejects_unsupported_file(tmp_path: Path) -> None:
    file_path = tmp_path / "document.pdf"
    file_path.write_bytes(b"pdf")

    with pytest.raises(ValueError):
        collect_input_files(file_path)


def test_build_tesseract_command_includes_optional_flags() -> None:
    config = OCRConfig(lang="chi_sim", psm=6, oem=1)
    command = build_tesseract_command(Path("image.png"), config)

    assert command == [
        "tesseract",
        "image.png",
        "stdout",
        "-l",
        "chi_sim",
        "--psm",
        "6",
        "--oem",
        "1",
    ]
