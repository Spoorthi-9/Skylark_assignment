import pandas as pd
import numpy as np

class DataResilienceEngine:
    """Cleans, normalizes, and documents quality caveats in messy Monday.com datasets."""

    @staticmethod
    def clean_deals_data(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
        caveats = []
        df = df.copy()

        if df.empty:
            return df, ["Deals board returned no data."]

        # 1. Clean Deal Value / Revenue
        val_cols = [c for c in df.columns if any(k in c.lower() for k in ["value", "amount", "deal", "revenue"])]
        for col in val_cols:
            raw_missing = df[col].isna().sum()
            if raw_missing > 0:
                caveats.append(f"Found {raw_missing} deals with missing '{col}' values (treated as $0).")
            
            df[col] = (
                df[col]
                .astype(str)
                .str.replace(r"[\$,]", "", regex=True)
                .str.extract(r"(\d+\.?\d*)")[0]
            )
            df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0.0)

        # 2. Normalize Dates
        date_cols = [c for c in df.columns if "date" in c.lower() or "close" in c.lower() or "created" in c.lower()]
        for col in date_cols:
            unparsed = df[col].isna().sum()
            df[col] = pd.to_datetime(df[col], errors="coerce")
            new_unparsed = df[col].isna().sum() - unparsed
            if new_unparsed > 0:
                caveats.append(f"Could not parse {new_unparsed} invalid date entries in column '{col}'.")

        # 3. Text Normalization (Sectors / Pipeline Stages)
        text_cols = [c for c in df.columns if any(k in c.lower() for k in ["sector", "industry", "stage", "status"])]
        for col in text_cols:
            df[col] = df[col].astype(str).str.strip().str.title()
            df[col] = df[col].replace({"Nan": "Unknown", "None": "Unknown", "": "Unknown"})

        return df, caveats

    @staticmethod
    def clean_work_orders_data(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
        caveats = []
        df = df.copy()

        if df.empty:
            return df, ["Work Orders board returned no data."]

        # Normalize dates
        date_cols = [c for c in df.columns if "date" in c.lower() or "start" in c.lower() or "end" in c.lower()]
        for col in date_cols:
            df[col] = pd.to_datetime(df[col], errors="coerce")

        # Clean text & operational status
        for col in df.columns:
            if df[col].dtype == "object":
                df[col] = df[col].astype(str).str.strip()
                df[col] = df[col].replace({"nan": "Unspecified", "None": "Unspecified", "": "Unspecified"})

        return df, caveats