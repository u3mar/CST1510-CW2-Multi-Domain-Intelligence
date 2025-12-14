import pandas as pd
from database.db_manager import DatabaseManager


class IncidentManager:
    def __init__(self):
        self.db = DatabaseManager()

    def get_all_incidents(self) -> pd.DataFrame:
        rows = self.db.get_all_cyber_incidents()

        if not rows:
            return pd.DataFrame()

        df = pd.DataFrame([dict(row) for row in rows])
        df.columns = [c.lower().strip() for c in df.columns]

        # common alternative names (just in case)
        rename_map = {
            "severity_level": "severity",
            "risk": "severity",
            "type": "category",
        }
        for old, new in rename_map.items():
            if old in df.columns and new not in df.columns:
                df = df.rename(columns={old: new})

        return df

    def get_severity_counts(self) -> pd.DataFrame:
        df = self.get_all_incidents()
        if df.empty or "severity" not in df.columns:
            return pd.DataFrame(columns=["severity", "count"])
        return df.groupby("severity").size().reset_index(name="count")

    def get_category_counts(self) -> pd.DataFrame:
        df = self.get_all_incidents()
        if df.empty or "category" not in df.columns:
            return pd.DataFrame(columns=["category", "count"])
        return df.groupby("category").size().reset_index(name="count")

    def get_simple_context_text(self, limit: int = 20) -> str:
        df = self.get_all_incidents()
        if df.empty:
            return "No incidents available."

        # keep only useful columns for AI context
        keep = [c for c in ["title", "category", "severity", "status"] if c in df.columns]
        if not keep:
            return "Incidents exist, but columns are not in expected format."

        small = df[keep].head(limit)
        return small.to_csv(index=False)

    def close(self):
        self.db.close()
