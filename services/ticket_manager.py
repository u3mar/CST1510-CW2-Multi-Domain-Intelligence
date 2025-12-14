import pandas as pd
from database.db_manager import DatabaseManager


class TicketManager:
    def __init__(self):
        # Manager uses DatabaseManager
        self.db = DatabaseManager()

    def get_all_tickets(self) -> pd.DataFrame:
        # Read tickets from DB and convert to DataFrame
        rows = self.db.get_all_it_tickets()
        df = pd.DataFrame([dict(r) for r in rows])

        if df.empty:
            return df

        # Normalize column names
        df.columns = [c.strip().lower() for c in df.columns]

        # Fix common alternative column names
        rename_map = {
            "state": "status",
            "ticket_status": "status",
            "assigned": "assigned_to",
            "assignee": "assigned_to",
            "priority_level": "priority",
            "urgency": "priority",
        }

        for old, new in rename_map.items():
            if old in df.columns and new not in df.columns:
                df = df.rename(columns={old: new})

        return df

    def get_status_counts(self) -> pd.DataFrame:
        # Group tickets by status
        df = self.get_all_tickets()
        if df.empty or "status" not in df.columns:
            return pd.DataFrame(columns=["status", "count"])
        return df.groupby("status").size().reset_index(name="count")

    def get_priority_counts(self) -> pd.DataFrame:
        # Group tickets by priority
        df = self.get_all_tickets()
        if df.empty or "priority" not in df.columns:
            return pd.DataFrame(columns=["priority", "count"])
        return df.groupby("priority").size().reset_index(name="count")

    def add_ticket(self, status: str, priority: str, assigned_to: str, category: str, description: str):
        # Create ticket
        self.db.create_it_ticket(status, priority, assigned_to, category, description)

    def delete_ticket(self, ticket_id: int):
        # Delete ticket
        self.db.delete_it_ticket(ticket_id)

    def update_ticket_status(self, ticket_id: int, new_status: str):
        # Update ticket status (full CRUD)
        self.db.update_it_ticket_status(ticket_id, new_status)

    def close(self):
        # Close connection
        self.db.close()
