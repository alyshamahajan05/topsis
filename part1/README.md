# Part 1: TOPSIS Command-Line Implementation

Standalone Python script for running TOPSIS (Technique for Order Preference by Similarity to Ideal Solution) from the command line.

## Contents

- `topsis.py` — Main script
- `data.xlsx` — Sample input
- `result.csv` — Sample output (generated)

## Prerequisites

```bash
pip install pandas numpy openpyxl
```

## Usage

```bash
python topsis.py <inputFile> <weights> <impacts> <outputFile>
```

### Example

```bash
python topsis.py data.xlsx "1,1,1,1,1" "+,+,+,+,+" result.csv
```

### Arguments

| Argument | Description |
|----------|-------------|
| `inputFile` | CSV or Excel (.xlsx) file path |
| `weights` | Comma-separated weights (e.g., `"1,1,1,1,1"`) |
| `impacts` | `+` or `-` per criterion (e.g., `"+,+,+,+,+"`) |
| `outputFile` | Output CSV path |

## Input Format

- **Column 1:** Alternative names
- **Columns 2–N:** Numeric criteria (minimum 3 columns total)

## Output

CSV with original data plus **Topsis Score** and **Rank** columns. Rank 1 = best alternative.

## Validations

- Input file must exist
- At least 3 columns required
- Criteria columns must be numeric
- Weights and impacts count must match criteria count
- Impacts must be `+` or `-`
