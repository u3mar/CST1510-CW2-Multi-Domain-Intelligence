import os
import sqlite3
import pandas as pd

# Path to database file
DB_PATH = "platform.db"

# Folder where CSV files are stored
DATA_DIR = "data"


def load_csv_to_table(conn, csv_path, table_name):
    """
    Load one CSV file into a SQLite table.
    Before insert, clean column names to match database table.
    """
    df = pd.read_csv(csv_path)

    # ----- DATASETS METADATA TABLE -----
    if table_name == "datasets_metadata":
        # Remove ID column (SQLite creates ID automatically)
        if "dataset_id" in df.columns:
            df = df.drop(columns=["dataset_id"])

        # Rename rows column to match table
        if "rows" in df.columns:
            df = df.rename(columns={"rows": "num_rows"})

        # Remove columns column (not used in database)
        if "columns" in df.columns:
            df = df.drop(columns=["columns"])

        # Rename uploaded_by to owner
        if "uploaded_by" in df.columns:
            df = df.rename(columns={"uploaded_by": "owner"})

        if "upload_date" in df.columns:
            df = df.rename(columns={"upload_date": "created_at"})

    # ----- IT TICKETS TABLE -----
    if table_name == "it_tickets":
        # Remove ID column
        if "ticket_id" in df.columns:
            df = df.drop(columns=["ticket_id"])

        # Remove columns not used in database
        if "resolution_time_hours" in df.columns:
            df = df.drop(columns=["resolution_time_hours"])

    # ----- CYBER INCIDENTS TABLE -----
    if table_name == "cyber_incidents":
        # Remove incident_id column
        if "incident_id" in df.columns:
            df = df.drop(columns=["incident_id"])

    # Insert data into database table
    df.to_sql(table_name, conn, if_exists="append", index=False)

    return len(df)


def main():
    # Check if database exists
    if not os.path.exists(DB_PATH):
        print("Database file not found.")
        return

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    try:
        # CSV file paths
        cyber_csv = os.path.join(DATA_DIR, "cyber_incidents.csv")
        data_csv = os.path.join(DATA_DIR, "datasets_metadata.csv")
        it_csv = os.path.join(DATA_DIR, "it_tickets.csv")

        # Check how many rows already exist
        cursor.execute("SELECT COUNT(*) FROM cyber_incidents")
        cyber_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM datasets_metadata")
        data_count = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM it_tickets")
        it_count = cursor.fetchone()[0]

        # Load data only if table is empty
        if cyber_count == 0 and os.path.exists(cyber_csv):
            rows = load_csv_to_table(conn, cyber_csv, "cyber_incidents")
            print("Loaded cyber incidents:", rows)
        else:
            print("Cyber incidents already exist:", cyber_count)

        if data_count == 0 and os.path.exists(data_csv):
            rows = load_csv_to_table(conn, data_csv, "datasets_metadata")
            print("Loaded datasets:", rows)
        else:
            print("Datasets already exist:", data_count)

        if it_count == 0 and os.path.exists(it_csv):
            rows = load_csv_to_table(conn, it_csv, "it_tickets")
            print("Loaded IT tickets:", rows)
        else:
            print("IT tickets already exist:", it_count)

    finally:
        conn.close()


if __name__ == "__main__":
    main()
