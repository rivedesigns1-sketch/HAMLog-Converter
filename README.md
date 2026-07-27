# <p align="center">HAMLog Converter</p>

<p align="center">
  <img src="assets/images/logo.png" alt="HAMLog Converter Logo" width="220">
</p>

<p align="center">

**CSV to ADIF Converter for Amateur Radio Operators**

# 🚀 Quick Start

## Windows

1. Download **HAMLog Converter.exe** from the **Releases** page.
2. Double-click the executable.
3. If Windows SmartScreen appears, click **More info** → **Run anyway**.

---

## macOS

1. Download **HAMLog Converter-macOS.zip** from the **Releases** page.
2. Extract the ZIP file.
3. Open **HAMLog Converter.app**.
4. If macOS reports that the application is from an unidentified developer:
   - Right-click the application.
   - Select **Open**.
   - Click **Open** again.

---

## Source Code

Clone the repository:

```bash
git clone https://github.com/rivedesigns1-sketch/HAMLog-Converter.git
```

Create a virtual environment:

```bash
python -m venv hamlog_env
```

Activate it:

### macOS / Linux

```bash
source hamlog_env/bin/activate
```

### Windows

```bash
hamlog_env\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

---

Version **1.0.0**

</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS-success)
![ADIF](https://img.shields.io/badge/ADIF-3.1.4-orange)
![License](https://img.shields.io/badge/License-MIT-green)

</p>

---

# Overview

HAMLog Converter is a desktop application developed for Amateur Radio operators who need to convert logbooks from **CSV** format into the **ADIF 3.1.4** standard.

The application focuses on simplicity, reliability and ease of use, allowing operators to prepare their logs for import into services such as **QRZ**, **eQSL**, **Logbook of The World (LoTW)** and other software compatible with the ADIF standard.

---

# Features

- ✅ CSV to ADIF conversion
- ✅ ADIF 3.1.4 compatible
- ✅ Automatic validation of required fields
- ✅ User-friendly graphical interface
- ✅ Native support for Windows and macOS
- ✅ About window
- ✅ Custom application icon
- ✅ Modern project architecture

---

# Screenshots

## Main Window

> *(Add screenshot: docs/screenshots/main-window.png)*

---

## About Window

> *(Add screenshot: docs/screenshots/about-window.png)*

---

## Successful Conversion

> *(Add screenshot: docs/screenshots/conversion-success.png)*

---

# Requirements

- Python 3.13 or newer

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# Building

To build the application:

```bash
python build.py
```

The executable will be generated inside:

```text
dist/
```

---

# Project Structure

```text
HAMLog Converter
│
├── assets/
│   ├── icons/
│   └── images/
│
├── tools/
│
├── about.py
├── adif_writer.py
├── build.py
├── config.py
├── converter.py
├── csv_handler.py
├── main.py
├── resources.py
│
├── CHANGELOG.md
├── LICENSE
├── README.md
├── RELEASE_NOTES.md
├── requirements.txt
└── .gitignore
```

---

# Tested On

| Operating System | Status |
|-----------------|--------|
| Windows 11 | ✅ |
| macOS | ✅ |

---

# Roadmap

## Version 1.1

Planned improvements:

- Multiple CSV formats
- User preferences
- Automatic update checker
- Additional ADIF validation
- Localization (English / Spanish)

---

# Developer

**Luis Rivera**

Amateur Radio Callsign

**WP4TZY**

---

# License

Distributed under the **MIT License**.

See the LICENSE file for details.

---

# Changelog

See **CHANGELOG.md**

---

# Acknowledgments

Special thanks to the Amateur Radio community for continuing to promote experimentation, communication and technical learning around the world.

---

<p align="center">

**73!**

Made with ❤️ for Amateur Radio Operators.

</p>