import os

# Percorso della cartella già esistente
INPUT_FOLDER = r"C:\File Snowflake\20260327"

# === Connessione Snowflake ===
# Testata con utente cnichele, ma è possibile configurare con altri utenti (es.
SNOWFLAKE_CONFIG = {
    "user": "cnichele",
    "password": "3CzKqJXBXA8IiP1sRiz6",
    "account": "POGBDEZ-RJB91000",
    "warehouse": "COMPUTE_WH",
    "database": "TDP_TNX_DWH_DEV",
    "schema": "SUP_ACCOUNTING",
    "role": "ACCOUNTADMIN"  # opzionale ma consigliato
}

# Produzione
# SNOWFLAKE_CONFIG = {
#    "user": "TNE5771@TINEXTA.COM",
#    "password": "!20Tinexta26!Nimbus",
#    "account": "WL95386-JZ52064",
#    "warehouse": "COMPUTE_WH",
#    "database": "TDP_TNX_DWH_DEV",
#    "schema": "SUP_ACCOUNTING",
#    "role": "ACCOUNTADMIN"  # opzionale ma consigliato
#}