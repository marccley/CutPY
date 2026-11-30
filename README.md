# CutPY — Image Background Remover

A simple and lightweight desktop application in Python to remove image backgrounds locally (without relying on the internet or paid APIs), featuring a native **Tkinter** GUI and background processing with a progress dialog.

**Language:** English | [Português](README_pt.md)

---

## Features

- **Graphical file selection:** Native dialogs to choose the input image (`.jpg`, `.png`) and the output file location/name (`.png`).
- **100% local and offline processing:** Complete privacy and unlimited usage directly on your machine.
- **Responsive interface:** Runs in a separate *thread* with a progress dialog window and animated progress bar to prevent UI freezes during processing.
- **Preserved transparency:** Automatic export in PNG format with an Alpha channel (RGBA).

---

## Technologies & Credits

This project uses the background removal engine provided by the **[withoutbg](https://pypi.org)** library, available on PyPI.

- **AI Engine:** `withoutbg` (Open Weights — local execution via ONNX Runtime, combining smart routing between *withoutBG matting* and *BiRefNet* models).
- **Graphical User Interface:** `tkinter` and `tkinter.ttk` (Python standard library).
- **Concurrency:** `threading` (to keep the UI smooth during inference).

---

## Prerequisites

- **Python 3.10 or higher** (tested on Python 3.14).
- **Disk space:** On the **first run**, the `withoutbg` library will automatically download the model weights (~1.5 GB) from Hugging Face. After this initial download, the application works completely offline.
- **GPU (Optional):** By default, processing runs on CPU. If you have an NVIDIA GPU and want to speed up background removal, you can install CUDA support following the package's official documentation.

---

## Installation

1. **Clone the repository or navigate to the project folder:**
   ```bash
   git clone https://github.com/marccley/CutPY.git
   cd CutPY
   ```

2. **Create and activate a virtual environment (`.venv`):**

   * **Windows (PowerShell):**
     ```powershell
     python -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```

   * **Linux / macOS:**
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```

3. **Install the main dependency:**
   ```bash
   pip install withoutbg
   ```

---

## Usage

With the virtual environment activated, run the main script:

```bash
python main.py
```

1. Select the original image with a background (`.jpg` or `.png`).
2. Choose where to save the new background-free image (`.png`).
3. Wait for the **"Processing..."** window to finish removing the background.
4. A confirmation message will appear once the file is saved.

---

## Project Structure

```text
CutPY/
├── .venv/           # Python virtual environment
├── main.py          # Main application source code
└── README.md        # Project documentation
```

---

## License & Attributions

- The code in this repository is free to use and modify.
- The **withoutbg** package is distributed under the **Apache 2.0** license, using open weights that include components under the *Meta DINOv3 License*, *Apache 2.0* (Depth Anything V2), and *MIT* (BiRefNet) licenses. Check the [official PyPI page](https://pypi.org) for more details.
