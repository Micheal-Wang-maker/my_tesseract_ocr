from __future__ import annotations

from argparse import ArgumentParser
from pathlib import Path
import sys

from .core import DEFAULT_EXTENSIONS, OCRConfig, collect_input_files, run_ocr


def build_parser() -> ArgumentParser:
    parser = ArgumentParser(description="Run local OCR with Tesseract over images or folders.")
    parser.add_argument("input_path", help="Image file or directory to OCR.")
    parser.add_argument("--output-dir", help="Directory for output .txt files. If omitted, prints to stdout.")
    parser.add_argument("--lang", default="eng", help="Tesseract language code. Default: eng")
    parser.add_argument("--psm", type=int, help="Optional Tesseract page segmentation mode.")
    parser.add_argument("--oem", type=int, help="Optional Tesseract OCR engine mode.")
    parser.add_argument(
        "--extensions",
        default=",".join(sorted(DEFAULT_EXTENSIONS)),
        help="Comma-separated list of file extensions to scan when input is a directory.",
    )
    parser.add_argument(
        "--keep-blank-lines",
        action="store_true",
        help="Keep blank lines in normalized OCR output.",
    )
    parser.add_argument(
        "--tesseract-bin",
        default="tesseract",
        help="Path or command name for the Tesseract executable.",
    )
    return parser


def write_output(image_path: Path, text: str, output_dir: Path) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / f"{image_path.stem}.txt"
    target.write_text(text + "\n", encoding="utf-8")
    return target


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    input_path = Path(args.input_path)
    extensions = {item.strip().lower() for item in args.extensions.split(",") if item.strip()}
    config = OCRConfig(
        tesseract_bin=args.tesseract_bin,
        lang=args.lang,
        psm=args.psm,
        oem=args.oem,
        keep_blank_lines=args.keep_blank_lines,
    )

    try:
        files = collect_input_files(input_path, extensions)
        output_dir = Path(args.output_dir) if args.output_dir else None
        for index, image_path in enumerate(files):
            text = run_ocr(image_path, config)
            if output_dir is None:
                if len(files) > 1:
                    print(f"===== {image_path} =====")
                print(text)
                if index != len(files) - 1:
                    print()
            else:
                target = write_output(image_path, text, output_dir)
                print(f"Wrote {target}")
    except Exception as exc:  # pragma: no cover - CLI error path
        print(f"error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
