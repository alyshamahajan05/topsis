import sys
import os
import pandas as pd
import numpy as np

def error(msg):
    print("Error:", msg)
    sys.exit(1)

def topsis(input_file, weights, impacts, output_file):

    # ---------- File validation ----------
    if not os.path.exists(input_file):
        error("Input file not found")

    # ---------- Read file (CSV or Excel) ----------
    if input_file.endswith(".xlsx"):
        data = pd.read_excel(input_file)
    else:
        data = pd.read_csv(input_file)

    if data.shape[1] < 3:
        error("Input file must contain at least 3 columns")

    matrix = data.iloc[:, 1:]

    # ---------- Numeric check ----------
    if not all(np.issubdtype(dtype, np.number) for dtype in matrix.dtypes):
        error("Columns from 2nd to last must be numeric")

    # ---------- Weights & impacts ----------
    weights = list(map(float, weights.split(',')))
    impacts = impacts.split(',')

    if len(weights) != matrix.shape[1]:
        error("Number of weights must match number of criteria")

    if len(impacts) != matrix.shape[1]:
        error("Number of impacts must match number of criteria")

    for i in impacts:
        if i not in ['+', '-']:
            error("Impacts must be '+' or '-'")

    # ---------- STEP 1: Normalize ----------
    norm_matrix = matrix / np.sqrt((matrix ** 2).sum())

    # ---------- STEP 2: Apply weights ----------
    weighted_matrix = norm_matrix * weights

    # ---------- STEP 3: Ideal best & worst ----------
    ideal_best = []
    ideal_worst = []

    for i in range(len(impacts)):
        if impacts[i] == '+':
            ideal_best.append(weighted_matrix.iloc[:, i].max())
            ideal_worst.append(weighted_matrix.iloc[:, i].min())
        else:
            ideal_best.append(weighted_matrix.iloc[:, i].min())
            ideal_worst.append(weighted_matrix.iloc[:, i].max())

    ideal_best = np.array(ideal_best)
    ideal_worst = np.array(ideal_worst)

    # ---------- STEP 4: Distance ----------
    dist_best = np.sqrt(((weighted_matrix - ideal_best) ** 2).sum(axis=1))
    dist_worst = np.sqrt(((weighted_matrix - ideal_worst) ** 2).sum(axis=1))

    # ---------- STEP 5: Topsis score ----------
    score = dist_worst / (dist_best + dist_worst)

    data["Topsis Score"] = score
    data["Rank"] = score.rank(ascending=False).astype(int)

    data.to_csv(output_file, index=False)
    print("Result saved to", output_file)

# ---------- MAIN ----------
if __name__ == "__main__":

    if len(sys.argv) != 5:
        error("Usage: python topsis.py <inputFile> <weights> <impacts> <outputFile>")

    topsis(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
