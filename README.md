![Windows Compatibility](https://img.shields.io/badge/Windows-10%2C%2011-blue)
![Downloads](https://img.shields.io/github/downloads/LonDEV-pixel/BIP39-Seed-Phrase-Checker/total)

# BIP39 Seed Phrase Generator

**Seed Phrase Generator** is a desktop application developed for Windows that generates seed phrases in the BIP39 format, available in 10 different languages ​​and 5 different lengths (12, 15, 18, 21, and 24 words). It allows you to generate as many seed phrases as you like, in your chosen language and length.

Built by Python.


## Getting started

There are two ways to use BIP39 Seed Phrase Generator:

### Option A — Download a release (recommended)

Grab the latest build from the [Releases page]([https://github.com/](https://github.com/LonDEV-pixel/BIP39-Seed-Phrase-Checker/releases)). No Python installation needed. Just run the Seed Phrase Generator.exe

### Option B — Run from source

Requires **Python 3.10+** on **Windows 10/11**. Dependencies (installed from `requirements.txt`)

```powershell
pip install -r  requirements.txt
python main.py
```

## How to use

1. Launch the application
2. Select one of the 10 supported languages.
3. Select the number of words (12, 15, 18, 21, 24)
4. Enter how many seed phrases you want to be generated.
5. A folder named `bip39_generated_seeds.txt` will be created, containing seed phrases generated according to the quantity you specified.

## Features

- Support for generation in 10 different languages
- An executable (exe) build that works without requiring any coding knowledge or the installation of Python.
- 5 different word length options
- Automatic checksum verification. All generated seed phrases undergo a checksum check.
- It can be used entirely offline, which ensures security.

## Downloads

Latest public builds are on the [Releases page]([https://github.com/](https://github.com/LonDEV-pixel/BIP39-Seed-Phrase-Checker/releases)).
