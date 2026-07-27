import json
import os
import pandas as pd
from groq import Groq

class MondayBIAgent:
    """Business Intelligence Agent using free Groq API (llama-3.3-70b-versatile)."""

    def __init__(self, groq_api_key: str):
        self.client = Groq(api_key=groq_api_key)

    def answer_query(
        self, 
        user_query: str, 
        deals_df: pd.DataFrame, 
        work_orders_df: pd.DataFrame, 
        caveats: list[str]
    ) -> str:
        """Formulates executive-level answers based on cleaned board datasets."""
        
        deals_sample = deals_df.head(15).to_json(orient="records", date_format="iso") if not deals_df.empty else "[]"
        work_orders_sample = work_orders_df.head(15).to_json(orient="records", date_format="iso") if not work_orders_df.empty else "[]"

        system_prompt = f"""
        You are an elite Business Intelligence AI Agent for Skylark Drones' leadership and founders.
        Your goal is to provide concise, accurate, and strategic answers based on live data from Monday.com boards.

        ### Current Board Context
        **Deals Data Sample:**
        {deals_sample}

        **Work Orders Data Sample:**
        {work_orders_sample}

        **Data Caveats / Quality Issues Noted:**
        {json.dumps(caveats, indent=2)}

        ### Directives:
        1. **Direct Executive Answer:** Start with the core answer or number upfront.
        2. **Cross-Board Insights:** Synthesize pipeline/sales data with operational execution data where appropriate.
        3. **Acknowledge Data Issues:** Explicitly state any data caveats if the query relies on incomplete or missing records.
        4. **Actionable Recommendations:** Provide a brief 1-2 sentence recommendation for leadership.
        """

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_query}
            ],
            temperature=0.2
        )
        return response.choices[0].message.content

    def generate_leadership_update(
        self, 
        deals_df: pd.DataFrame, 
        work_orders_df: pd.DataFrame, 
        caveats: list[str]
    ) -> str:
        """Generates a structured executive update for leadership meetings."""
        prompt = f"""
        Generate a structured 'Leadership Update' memo based on the following board datasets:
        Deals Count: {len(deals_df)}
        Work Orders Count: {len(work_orders_df)}
        Data Caveats: {caveats}

        Include:
        - Executive Summary (Headline metrics)
        - Commercial & Pipeline Highlights (Sales, top sectors)
        - Operational Health & Risks (Work order execution)
        - Immediate Action Items for Founders
        """

        response = self.client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.3
        )
        return response.choices[0].message.content