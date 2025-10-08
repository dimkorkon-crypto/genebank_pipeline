import os 
import pandas as pd
import mysql.connector
from dotenv import load_dotenv
import shutil
from datetime import datetime

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_NAME = os.getenv("DB_NAME")

RAW_DIR = "data/raw"
PROCESSED_DIR = "data/processed"

def get_db_connection():
    return mysql.connector.connect(
        host = DB_HOST,
        user = DB_USER,
        password = DB_PASS,
        database = DB_NAME,
        charset = "utf8mb4"
    )

def clean_dataframe(df):
    df = df.fillna({
        "origin":"Unknown",
        "storage_location": "Unspecified",
        "note":""
    })

    if "collection_date" in df.columns:
        df["collection_date"] = pd.to_datetime(df["collection_date"], errors= "coerce")
        df["collection_date"] = df["collection_date"].dt.strftime("%Y-%m-%d")

    return df

def load_to_db(df):
    conn = get_db_connection()
    cursor = conn.cursor()


    insert_query = """
        INSERT INTO Samples (species_id, accession_code, collection_date, origin, storage_location, notes)
        VALUES (%s, %s, %s, %s, %s, %s)
    """

    for _, row in df.iterrows():
        if pd.isna(row["species_id"]):
            print(f"⚠️ No species_id: {row.to_dict()}")
            continue

        species_id = int(row["species_id"])
        collection_date = row["collection_date"] if pd.notna(row["collection_date"]) else None
        
        cursor.execute(insert_query, (
            species_id,
            row["accession_code"] if pd.notna(row["accession_code"]) else None,
            collection_date,
            row["origin"] if pd.notna(row["origin"]) else "Unknown",
            row["storage_location"] if pd.notna(row["storage_location"]) else "Unspecified",
            row["notes"] if pd.notna(row["notes"]) else ""
        ))

    conn.commit()
    cursor.close()
    conn.close()

def process_files():
    for file_name in os.listdir(RAW_DIR):
        if file_name.endswith(".xlsx") or file_name.endswith(".csv"):
            file_path = os.path.join(RAW_DIR, file_name)
            print(f" File Processing: {file_name}")

            if file_name.endswith(".xlsx"):
                df = pd.read_excel(file_path)
            else:
                df = pd.read_csv(file_path)

            df = clean_dataframe(df)

            load_to_db(df)

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            new_file_name = f"{timestamp}_{file_name}"
            shutil.move(file_path, os.path.join(PROCESSED_DIR, new_file_name))
            print(f"✅ Φορτώθηκε στη βάση και μετακινήθηκε: {new_file_name}")

if __name__ == "__main__":
    process_files()