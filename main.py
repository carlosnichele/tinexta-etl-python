from config import INPUT_FOLDER
from loader import clone_tables_for_backup, load_csv_to_table, sync_table_from_dev
import os

def main():
    # Clone delle tabelle per backup (opzionale ma consigliato)
    clone_tables_for_backup("FATTURATO")
    clone_tables_for_backup("INCASSATO")
    clone_tables_for_backup("RICAVI")

    # Carica i file CSV dentro DEV
    load_csv_to_table("FATTURATO", os.path.join(INPUT_FOLDER, "fatturato (12).csv"))
    load_csv_to_table("INCASSATO", os.path.join(INPUT_FOLDER, "incassato (12).csv"))
    load_csv_to_table("RICAVI", os.path.join(INPUT_FOLDER, "ricavi (12).csv"))

    # Sincronizza le tabelle da DEV a CERT e PROD
    sync_table_from_dev("FATTURATO")
    sync_table_from_dev("INCASSATO")
    sync_table_from_dev("RICAVI")

if __name__ == "__main__":
    main()
