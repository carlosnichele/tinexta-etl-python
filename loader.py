from snowflake_client import execute_query
from utils import normalize_path

# Mappature COPY INTO per ogni tabella
TABLE_COPY_MAPPINGS = {
    "FATTURATO": """
        COPY INTO TDP_TNX_DWH_DEV.SUP_ACCOUNTING.FATTURATO
        (
            COMPANY_CODE,
            FISCAL_YEAR,
            FISCAL_PERIOD,
            AMOUNT
        )
        FROM (
            SELECT 
                $2::VARCHAR(4),
                $4::NUMBER(38,0),
                $3::NUMBER(38,0),
                $1::NUMBER(15,2)
            FROM @{stage_name}
        )
        FILE_FORMAT = (TYPE = CSV FIELD_OPTIONALLY_ENCLOSED_BY='"' SKIP_HEADER=1);
    """,

    "INCASSATO": """
        COPY INTO TDP_TNX_DWH_DEV.SUP_ACCOUNTING.INCASSATO
        (
            COMPANY_CODE,
            FISCAL_YEAR,
            FISCAL_PERIOD,
            AMOUNT
        )
        FROM (
            SELECT 
                $2::VARCHAR(4),
                $4::NUMBER(38,0),
                $3::NUMBER(38,0),
                $1::NUMBER(15,2)
            FROM @{stage_name}
        )
        FILE_FORMAT = (TYPE = CSV FIELD_OPTIONALLY_ENCLOSED_BY='"' SKIP_HEADER=1);
    """,

    "RICAVI": """
        COPY INTO TDP_TNX_DWH_DEV.SUP_ACCOUNTING.RICAVI
        (
            COMPANY_CODE,
            FISCAL_YEAR,
            FISCAL_PERIOD,
            AMOUNT
        )
        FROM (
            SELECT 
                $2::VARCHAR(4),
                $4::NUMBER(38,0),
                $3::NUMBER(38,0),
                $1::NUMBER(15,2)
            FROM @{stage_name}
        )
        FILE_FORMAT = (TYPE = CSV FIELD_OPTIONALLY_ENCLOSED_BY='"' SKIP_HEADER=1);
    """
}

def clone_tables_for_backup(table_name):
    print(f"\n=== Clone tecnico per {table_name} ===")

    # Clone DEV
    execute_query(f"""
        CREATE OR REPLACE TABLE 
        TIL_TECH_DB.SCH_TDP_TNX_DWH_DEV.SUP_ACCOUNTING__{table_name}
        CLONE TDP_TNX_DWH_DEV.SUP_ACCOUNTING.{table_name};
    """)

    # Clone CERT
    execute_query(f"""
        CREATE OR REPLACE TABLE 
        TIL_TECH_DB.SCH_TDP_TNX_DWH_CERT.SUP_ACCOUNTING__{table_name}
        CLONE TDP_TNX_DWH_CERT.SUP_ACCOUNTING.{table_name};
    """)

    print(f"[OK] Clone tecnico creato per {table_name}")


def load_csv_to_table(table_name, csv_path):
    stage_name = f"STAGE_{table_name}"

    # 1) Crea lo stage se non esiste
    execute_query(f"CREATE STAGE IF NOT EXISTS {stage_name};")

    # 2) Normalizza il path locale
    normalized = normalize_path(csv_path)

    # 3) Carica il file nello stage
    put_cmd = f"PUT '{normalized}' @{stage_name} OVERWRITE=TRUE;"
    execute_query(put_cmd)

    # 4) TRUNCATE della tabella
    execute_query(f"TRUNCATE TABLE TDP_TNX_DWH_DEV.SUP_ACCOUNTING.{table_name};")

    # 5) COPY INTO specifico per tabella
    copy_template = TABLE_COPY_MAPPINGS[table_name]
    copy_cmd = copy_template.replace("{stage_name}", stage_name)

    execute_query(copy_cmd)

    print(f"[OK] Caricato {table_name}")

def sync_table_from_dev(table_name):
    execute_query(f"TRUNCATE TABLE TDP_TNX_DWH_CERT.SUP_ACCOUNTING.{table_name};")
    execute_query(f"""
        INSERT INTO TDP_TNX_DWH_CERT.SUP_ACCOUNTING.{table_name}
        SELECT * FROM TDP_TNX_DWH_DEV.SUP_ACCOUNTING.{table_name};
    """)

    execute_query(f"TRUNCATE TABLE TDP_TNX_DWH_PROD.SUP_ACCOUNTING.{table_name};")
    execute_query(f"""
        INSERT INTO TDP_TNX_DWH_PROD.SUP_ACCOUNTING.{table_name}
        SELECT * FROM TDP_TNX_DWH_DEV.SUP_ACCOUNTING.{table_name};
    """)

    print(f"[OK] Sincronizzato {table_name} da DEV → CERT/PROD")
