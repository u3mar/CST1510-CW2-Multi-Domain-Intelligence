import sqlite3
from typing import List

DB_PATH = "platform.db"


class DatabaseManager:
    """
    Simple database manager.
    Handles connection and CRUD operations.
    """

    def __init__(self, db_path: str = DB_PATH):
        # Open database connection
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.cur = self.conn.cursor()

    # ---------- COMMON HELPERS ----------

    def close(self):
        # Close database connection
        self.conn.close()

    def fetch_all(self, query: str, params: tuple = ()):
        # Run SELECT query and return many rows
        self.cur.execute(query, params)
        return self.cur.fetchall()

    def fetch_one(self, query: str, params: tuple = ()):
        # Run SELECT query and return one row
        self.cur.execute(query, params)
        return self.cur.fetchone()

    def _table_columns(self, table_name: str) -> List[str]:
        # Get real column names from table
        self.cur.execute(f"PRAGMA table_info({table_name})")
        return [row[1] for row in self.cur.fetchall()]

    # ---------- USERS ----------

    def get_user(self, username: str):
        # Get one user by username
        self.cur.execute(
            "SELECT * FROM users WHERE username = ?",
            (username,)
        )
        return self.cur.fetchone()

    def create_user(self, username: str, password_hash: str, role: str):
        # Create new user
        self.cur.execute(
            "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
            (username, password_hash, role)
        )
        self.conn.commit()

    # ---------- CYBER INCIDENTS ----------

    def get_all_cyber_incidents(self):
        # Read all cybersecurity incidents
        return self.fetch_all("SELECT * FROM cyber_incidents")

    # ---------- DATASETS ----------

    def get_all_datasets(self):
        # Read all datasets
        return self.fetch_all("SELECT * FROM datasets_metadata")

    # ---------- IT TICKETS ----------

    def get_all_it_tickets(self):
        # Read all IT tickets
        return self.fetch_all("SELECT * FROM it_tickets")

    def create_it_ticket(
        self,
        status: str,
        priority: str,
        assigned_to: str,
        category: str,
        description: str,
    ):
        # Create a new IT ticket
        cols = self._table_columns("it_tickets")

        data = {}

        if "status" in cols:
            data["status"] = status
        if "priority" in cols:
            data["priority"] = priority
        if "assigned_to" in cols:
            data["assigned_to"] = assigned_to
        if "category" in cols:
            data["category"] = category

        # Some tables use title instead of description
        if "description" in cols:
            data["description"] = description
        elif "title" in cols:
            data["title"] = description

        if not data:
            raise RuntimeError("No valid columns for it_tickets table")

        columns_sql = ", ".join(data.keys())
        placeholders = ", ".join(["?"] * len(data))
        values = tuple(data.values())

        self.cur.execute(
            f"INSERT INTO it_tickets ({columns_sql}) VALUES ({placeholders})",
            values
        )
        self.conn.commit()

    def delete_it_ticket(self, ticket_id: int):
        # Delete ticket by ID
        self.cur.execute(
            "DELETE FROM it_tickets WHERE id = ?",
            (ticket_id,)
        )
        self.conn.commit()

    def update_it_ticket_status(self, ticket_id: int, new_status: str):
        # Update ticket status
        if "status" not in self._table_columns("it_tickets"):
            raise RuntimeError("Status column not found")

        self.cur.execute(
            "UPDATE it_tickets SET status = ? WHERE id = ?",
            (new_status, ticket_id)
        )
        self.conn.commit()
