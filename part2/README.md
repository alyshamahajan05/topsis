# Part 2: TOPSIS Python Package

Installable Python package that provides a global `topsis` command for multi-criteria decision making.

**Package name:** Topsis-Alysha-102303731

## Contents

- `setup.py` — Package configuration
- `topsis/` — Package source code
- `dist/` — Built distributions (.whl, .tar.gz)
- `data.xlsx` — Sample input

## Installation

### From source

```bash
cd part2
pip install .
```

### From wheel

```bash
pip install dist/topsis_alysha_102303731-1.0.0-py3-none-any.whl
```

### Build for distribution

```bash
pip install build
python -m build
```

## Usage

After installation:

```bash
topsis <inputFile> <weights> <impacts> <outputFile>
```

### Example

```bash
topsis data.xlsx "1,1,1,1,1" "+,+,+,+,+" output.csv
```

## Input Format

- **Column 1:** Alternatives
- **Remaining columns:** Numeric criteria (min 3 columns)

## Output

CSV with **Topsis Score** and **Rank** columns added.

## Dependencies

- pandas
- numpy
- openpyxl

## Uninstall

```bash
pip uninstall Topsis-Alysha-102303731
```
