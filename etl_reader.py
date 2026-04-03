import os
import csv

def read_csv_file(filepath):
    """
    Legge un file CSV e ritorna una lista di dizionari.
    Ogni riga diventa un dict con chiave = nome colonna.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File non trovato: {filepath}")

    rows = []
    with open(filepath, mode="r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)

    return rows
