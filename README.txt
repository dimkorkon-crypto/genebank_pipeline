# Genebank ETL Pipeline

This project implements an **automated ETL (Extract – Transform – Load) pipeline** for the [Genebank Database](https://github.com/dimkorkon-crypto/genebank_project).  
The pipeline ingests Excel/CSV files containing genetic sample data, applies cleaning and validation, and loads them into a MySQL database.  
Processed files are automatically archived with timestamps for traceability.

---

## 🚀 Overview

- **Extract** → Reads Excel/CSV files from `data/raw/`.
- **Transform** → Cleans and validates data with [pandas](https://pandas.pydata.org/):
  - Fixes missing values (`origin`, `storage_location`, `notes`).
  - Converts and validates `collection_date`.
  - Skips rows without mandatory `species_id`.
- **Load** → Inserts records into the `Samples` table in MySQL.
  - Handles duplicates via `ON DUPLICATE KEY UPDATE`.
- **Archive** → Moves processed files to `data/processed/` with timestamped filenames.

---

## 🛠️ Tech Stack

- **Python 3**
- **Pandas** for data cleaning
- **MySQL** for data storage
- **mysql-connector-python** for DB connection
- **dotenv** for environment variables

---

## 📂 Project Structure
   genebank-pipeline/
│── pipeline.py # Main ETL script
│── requirements.txt # Python dependencies
│── .env.example # Example environment variables
│── data/
  ├── raw/ # Incoming files (to be processed)
  └── processed/ # Archived processed files


## ⚙️ Setup & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/genebank-pipeline.git
   cd genebank-pipeline

2. Install dependencies:
pip install -r requirements.txt

3. Configure database connection in .env:
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=genebank

4. Place Excel/CSV files in data/raw/ with columns:
species_id | accession_code | collection_date | origin | storage_location | notes

5. Run the pipeline:
python pipeline.py
