import pandas as pd
from database.db_manager import DatabaseManager


class DatasetManager:
    def __init__(self):
        self.db = DatabaseManager()

    def get_all_datasets(self) -> pd.DataFrame:
        rows = self.db.get_all_datasets()

        if not rows:
            return pd.DataFrame()

        df = pd.DataFrame([dict(row) for row in rows])
        df.columns = [c.lower().strip() for c in df.columns]

        # common renames (if CSV had different names)
        rename_map = {
            "rows": "num_rows",
            "uploaded_by": "owner",
            "upload_date": "created_at",
        }
        for old, new in rename_map.items():
            if old in df.columns and new not in df.columns:
                df = df.rename(columns={old: new})

        return df

    def get_source_counts(self) -> pd.DataFrame:
        df = self.get_all_datasets()
        if df.empty or "source" not in df.columns:
            return pd.DataFrame(columns=["source", "count"])
        return df.groupby("source").size().reset_index(name="count")

    def close(self):
        self.db.close()
