# CutPY — Image Background Remover

CutPY is a small Python desktop application that removes image backgrounds locally. It uses a native Tkinter interface and runs image processing in a background thread so the window remains responsive.

**Language:** English | [Português](README_pt.md)

## Features

- Choose a source image (`.jpg` or `.png`) and a destination for the result (`.png`) using native file dialogs.
- Process images on your computer with the `withoutbg` package.
- Save the result as a PNG with transparency.
- See an animated progress indicator while processing runs.

## Requirements

- Python 3.10 or newer.
- Tkinter, which is included with most Python installations. On some Linux distributions, it may need to be installed separately.
- Internet access and approximately 1.5 GB of free disk space for the first run, when the model weights are downloaded. Once downloaded, model inference can run locally without an internet connection.

Processing uses the CPU by default. Optional GPU acceleration depends on your hardware and the supported ONNX Runtime setup.

## Installation

Clone the repository and enter its directory:

```bash
git clone https://github.com/marccley/CutPY.git
cd CutPY
```

Create and activate a virtual environment:

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the pinned dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application from the project directory:

```bash
python main.py
```

1. Select a JPG or PNG image with a background.
2. Choose where to save the transparent PNG.
3. Wait for processing to finish. CutPY will show a confirmation when the file is saved.

## Project files

```text
CutPY/
├── main.py          # Application source code
├── requirements.txt # Python dependencies
├── README.md        # English documentation
├── README_pt.md     # Portuguese documentation
└── LICENSE          # MIT License
```

## Third-party software

CutPY uses [`withoutbg`](https://pypi.org/project/withoutbg/) for background removal. Its package and model weights are subject to their respective licenses and terms; review the package documentation and model licenses before redistribution or other use. The MIT License in this repository applies to CutPY's own code and does not replace third-party licenses.

## License

CutPY's code is available under the MIT License. See [LICENSE](LICENSE) for the full text in English and a Portuguese translation.
