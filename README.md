# my_tesseract_ocr

`my_tesseract_ocr` is a small command-line wrapper around the `tesseract` OCR engine for developers who want a simple, scriptable way to extract text from local images.

It is designed for lightweight workflows such as:

- batch OCR over screenshot folders
- quick text extraction during documentation work
- preprocessing image-based notes before indexing or search
- integrating OCR into personal automation scripts

## Why this project exists

Many OCR workflows start with "I just want to run Tesseract on a folder and get usable text files out." This project focuses on that narrow use case:

- no GUI
- no heavy service layer
- minimal configuration
- easy to automate from terminals and scripts

## Features

- OCR a single image file
- OCR an entire directory recursively
- Save output to stdout or to `.txt` files
- Filter files by extension
- Pass through common `tesseract` options like language, PSM, and OEM
- Normalize OCR output for cleaner downstream processing

## Requirements

- Python 3.11+
- `tesseract` installed and available on `PATH`

To verify your local setup:

```bash
tesseract --version
```

## Installation

Clone the repository and install it in editable mode:

```bash
pip install -e .
```

## Quick start

OCR a single image and print the extracted text:

```bash
my-tesseract-ocr image.png
```

OCR a directory and write one text file per image:

```bash
my-tesseract-ocr ./screenshots --output-dir ./ocr-text
```

Use a different language model:

```bash
my-tesseract-ocr receipt.jpg --lang chi_sim
```

Tune page segmentation mode:

```bash
my-tesseract-ocr scan.png --psm 6
```

## Usage

```text
usage: my-tesseract-ocr [-h] [--output-dir OUTPUT_DIR] [--lang LANG]
                        [--psm PSM] [--oem OEM] [--extensions EXTENSIONS]
                        [--keep-blank-lines] [--tesseract-bin TESSERACT_BIN]
                        input_path
```

## Development

Run tests:

```bash
python -m pytest
```

## Roadmap

See [ROADMAP.md](ROADMAP.md).

## License

MIT
