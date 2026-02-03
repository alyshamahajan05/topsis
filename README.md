# TOPSIS - Multi-Criteria Decision Making Project

A complete implementation of **TOPSIS** (Technique for Order Preference by Similarity to Ideal Solution) across three progressive parts: a command-line tool, an installable Python package, and a web application with email delivery.

**Author:** Alysha (102303731)

---

## Table of Contents

1. [Overview](#overview)
2. [Part 1: Command-Line Implementation](#part-1-command-line-implementation)
3. [Part 2: Python Package](#part-2-python-package)
4. [Part 3: Web Application](#part-3-web-application)
5. [TOPSIS Algorithm](#topsis-algorithm)
6. [Input/Output Format](#inputoutput-format)

---

## Overview

| Part | Description | Key Features |
|------|-------------|--------------|
| **Part 1** | Standalone Python script | Command-line interface, CSV/Excel input |
| **Part 2** | Installable Python package | `pip install`, global `topsis` command |
| **Part 3** | Web application | Flask UI, file upload, email results |

---

## Part 1: Command-Line Implementation

**Location:** `part1/`

### Contents

| File | Description |
|------|-------------|
| `topsis.py` | Main TOPSIS implementation script |
| `data.xlsx` | Sample input data |
| `result.csv` | Sample output (generated after running) |

### Prerequisites

- Python 3.x
- `pandas`, `numpy`, `openpyxl` (for Excel support)

### Installation

```bash
cd part1
pip install pandas numpy openpyxl
```

### Usage

```bash
python topsis.py <inputFile> <weights> <impacts> <outputFile>
```

**Arguments:**

| Argument | Description | Example |
|----------|-------------|---------|
| `inputFile` | Path to CSV or .xlsx file | `data.xlsx` |
| `weights` | Comma-separated weights per criterion | `"1,1,1,1,1"` |
| `impacts` | `+` (benefit) or `-` (cost) per criterion | `"+,+,+,+,+"` |
| `outputFile` | Path for result CSV | `result.csv` |

**Example:**

```bash
python topsis.py data.xlsx "1,1,1,1,1" "+,+,+,+,+" result.csv
```

### Validations

| Check | Error Message |
|-------|---------------|
| Input file not found | `Error: Input file not found` |
| Fewer than 3 columns | `Error: Input file must contain at least 3 columns` |
| Non-numeric criteria | `Error: Columns from 2nd to last must be numeric` |
| Weights count mismatch | `Error: Number of weights must match number of criteria` |
| Impacts count mismatch | `Error: Number of impacts must match number of criteria` |
| Invalid impacts | `Error: Impacts must be '+' or '-'` |
| Wrong arguments | `Error: Usage: python topsis.py <inputFile> <weights> <impacts> <outputFile>` |

---

## Part 2: Python Package

**Location:** `part2/`

**PyPI:** [topsis-alysha-102303731](https://pypi.org/project/topsis-alysha-102303731/)

### Contents

| Item | Description |
|------|-------------|
| `setup.py` | Package configuration and build script |
| `topsis/` | Package directory with core logic |
| `dist/` | Built `.whl` and `.tar.gz` distributions |
| `data.xlsx` | Sample input |

### Prerequisites

- Python 3.x
- setuptools

### Installation

**Option 1: Install from PyPI**

```bash
pip install topsis-alysha-102303731
```

**Option 2: Install from source**

```bash
cd part2
pip install .
```

**Option 3: Install from built wheel**

```bash
pip install dist/topsis_alysha_102303731-1.0.0-py3-none-any.whl
```

**Option 4: Build first (for distribution)**

```bash
pip install build
python -m build
pip install dist/topsis_alysha_102303731-1.0.0-py3-none-any.whl
```

### Usage

After installation, the `topsis` command is available globally:

```bash
topsis <inputFile> <weights> <impacts> <outputFile>
```

**Example:**

```bash
topsis data.xlsx "1,1,1,1,1" "+,+,+,+,+" output.csv
```

### Package Structure

```
part2/
├── setup.py
├── topsis/
│   ├── __init__.py
│   ├── topsis.py
│   └── LICENSE
├── build/
├── dist/
└── data.xlsx
```

### Uninstall

```bash
pip uninstall Topsis-Alysha-102303731
```

---

## Part 3: Web Application

**Location:** `part3/`

### Contents

| File | Description |
|------|-------------|
| `app.py` | Flask application, routes, email logic |
| `topsis.py` | TOPSIS implementation (raises exceptions for web errors) |
| `templates/index.html` | Web form UI |
| `requirements.txt` | Python dependencies |
| `.env` | Email credentials (create manually) |

### Prerequisites

- Python 3.x
- Gmail account with App Password

### Setup

1. **Navigate and create virtual environment:**

```bash
cd part3
python -m venv venv
venv\Scripts\activate    # Windows
# source venv/bin/activate  # Linux/Mac
```

2. **Install dependencies:**

```bash
pip install -r requirements.txt
```

3. **Create `.env` file** in `part3/`:

```
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_APP_PASSWORD=your_16_char_app_password
```

**Gmail App Password:** Google Account → Security → 2-Step Verification → App passwords → Generate

### Running

```bash
python app.py
```

Open **http://127.0.0.1:5000** in your browser.

### Web Form

- **Upload Input File:** CSV or Excel (.xlsx)
- **Weights:** Comma-separated (e.g., `1,1,1,1,1`)
- **Impacts:** `+` or `-` per criterion (e.g., `+,+,+,+,+`)
- **Email Address:** Where to receive the result
- Click **Calculate & Send Result**

### Application Flow

1. User submits form with file, weights, impacts, email
2. File saved to `uploads/`
3. TOPSIS runs; result saved to `results/result.csv`
4. Email sent via Gmail SMTP with CSV attached
5. Success message displayed

### Dependencies

- `flask` — Web framework
- `pandas` — Data handling
- `numpy` — Numerical operations
- `openpyxl` — Excel support
- `python-dotenv` — Environment variables

---

## TOPSIS Algorithm

All three parts implement the same algorithm:

1. **Normalize** decision matrix: \( r_{ij} = x_{ij} / \sqrt{\sum x_{ij}^2} \)
2. **Apply weights**: \( v_{ij} = w_j \times r_{ij} \)
3. **Ideal Best/Worst**: For `+` criteria: best=max, worst=min; for `-`: best=min, worst=max
4. **Distances**: Euclidean distance to ideal best (\(D^+\)) and ideal worst (\(D^-\))
5. **Score**: \( S_i = D^- / (D^+ + D^-) \)
6. **Rank**: Higher score = better alternative (Rank 1 = best)

---

## Input/Output Format

### Input

| Column 1 | Column 2 | ... | Column N |
|----------|----------|-----|----------|
| Alternative name | Criterion 1 | ... | Criterion N-1 |

- First column: alternative names
- Remaining columns: numeric criteria (min 3 columns total)

### Weights & Impacts

- **Weights:** One per criterion, comma-separated (e.g., `1,1,1,1,1`)
- **Impacts:** `+` = benefit (higher better), `-` = cost (lower better)

### Output

Input columns plus:

| Topsis Score | Rank |
|--------------|------|
| 0.738... | 1 |
| 0.641... | 2 |
| ... | ... |

---

## Quick Reference

| Task | Command |
|------|---------|
| Run Part 1 | `python part1/topsis.py data.xlsx "1,1,1,1,1" "+,+,+,+,+" result.csv` |
| Install Part 2 | `pip install part2/` |
| Run Part 2 | `topsis data.xlsx "1,1,1,1,1" "+,+,+,+,+" result.csv` |
| Run Part 3 | `cd part3 && pip install -r requirements.txt && python app.py` |
