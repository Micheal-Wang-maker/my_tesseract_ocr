"""Utilities for running local OCR with Tesseract."""

from .core import OCRConfig, collect_input_files, normalize_ocr_text, run_ocr

__all__ = ["OCRConfig", "collect_input_files", "normalize_ocr_text", "run_ocr"]
