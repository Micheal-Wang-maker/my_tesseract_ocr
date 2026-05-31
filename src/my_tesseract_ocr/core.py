from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import shutil
import subprocess


DEFAULT_EXTENSIONS = {".png", ".jpg", ".jpeg", ".bmp", ".tif", ".tiff", ".webp"}


@dataclass(slots=True)
class OCRConfig:
    tesseract_bin: str = "tesseract"
    lang: str = "eng"
    psm: int | None = None
    oem: int | None = None
    keep_blank_lines: bool = False


def collect_input_files(input_path: Path, extensions: set[str] | None = None) -> list[Path]:
    """Collect supported image files from a path."""
    normalized_extensions = {ext.lower() for ext in (extensions or DEFAULT_EXTENSIONS)}
    if input_path.is_file():
        if input_path.suffix.lower() not in normalized_extensions:
            raise ValueError(f"Unsupported file extension: {input_path.suffix}")
        return [input_path]

    if not input_path.exists():
        raise FileNotFoundError(f"Input path does not exist: {input_path}")

    if not input_path.is_dir():
        raise ValueError(f"Input path must be a file or directory: {input_path}")

    files = sorted(
        candidate
        for candidate in input_path.rglob("*")
        if candidate.is_file() and candidate.suffix.lower() in normalized_extensions
    )
    if not files:
        raise FileNotFoundError(f"No supported image files found in: {input_path}")
    return files


def normalize_ocr_text(text: str, *, keep_blank_lines: bool = False) -> str:
    """Clean OCR output for easier downstream use."""
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").replace("\r", "\n").split("\n")]
    if not keep_blank_lines:
        lines = [line for line in lines if line.strip()]
    return "\n".join(lines).strip()


def build_tesseract_command(image_path: Path, config: OCRConfig) -> list[str]:
    command = [config.tesseract_bin, str(image_path), "stdout", "-l", config.lang]
    if config.psm is not None:
        command.extend(["--psm", str(config.psm)])
    if config.oem is not None:
        command.extend(["--oem", str(config.oem)])
    return command


def ensure_tesseract_available(binary_name: str) -> None:
    if shutil.which(binary_name) is None:
        raise FileNotFoundError(
            f"Tesseract binary not found: {binary_name}. Install Tesseract and ensure it is on PATH."
        )


def run_ocr(image_path: Path, config: OCRConfig) -> str:
    """Run OCR for a single image."""
    ensure_tesseract_available(config.tesseract_bin)
    command = build_tesseract_command(image_path, config)
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        stderr = result.stderr.strip() or "Unknown Tesseract error"
        raise RuntimeError(f"OCR failed for {image_path}: {stderr}")
    return normalize_ocr_text(result.stdout, keep_blank_lines=config.keep_blank_lines)
