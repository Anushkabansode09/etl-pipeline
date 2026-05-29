import pandas as pd
from sqlalchemy import create_engine, text
import os
from dotenv import load_dotenv

load_dotenv()

def get_engine():
    user = os.getenv('DB_USER')
    password = os.getenv('DB_PASSWORD')
    host = os.getenv('DB_HOST')
    port = os.getenv('DB_PORT')
    dbname = os.getenv('DB_NAME')
    return create_engine(f'postgresql+psycopg2://{user}:{password}@{host}:{port}/{dbname}')

def load(tables: dict):
    engine = get_engine()
    print("[LOAD] Connected to PostgreSQL")

    with engine.connect() as conn:
        # Create tables explicitly before loading
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS respondents (
                response_id INTEGER PRIMARY KEY,
                "Country" TEXT,
                "Age" TEXT,
                "EdLevel" TEXT,
                "Employment" TEXT,
                "YearsCode" FLOAT,
                "YearsCodePro" FLOAT,
                "DevType" TEXT,
                "OrgSize" TEXT
            );
        """))
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS salaries (
                response_id INTEGER,
                "Currency" TEXT,
                "CompTotal" FLOAT,
                "CompFreq" TEXT,
                "Country" TEXT
            );
        """))
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS technologies (
                response_id INTEGER,
                language TEXT
            );
        """))
        conn.commit()

    for table_name, df in tables.items():
        df.to_sql(table_name, engine, if_exists='replace', index=False)
        print(f"[LOAD] Loaded '{table_name}' → {len(df)} rows")

    print("[LOAD] All tables loaded successfully.")