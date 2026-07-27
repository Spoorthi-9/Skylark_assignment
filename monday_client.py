import os
import requests
import pandas as pd
from typing import Dict, Any, List, Optional

class MondayClient:
    """Client for querying Monday.com GraphQL API dynamically."""
    
    API_URL = "https://api.monday.com/v2"

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("MONDAY_API_KEY")
        if not self.api_key:
            raise ValueError("MONDAY_API_KEY is missing. Please set it in environment or UI.")
        self.headers = {
            "Authorization": self.api_key,
            "Content-Type": "application/json",
            "API-Version": "2023-10"
        }

    def _execute_query(self, query: str, variables: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Executes raw GraphQL query against Monday.com."""
        payload = {"query": query}
        if variables:
            payload["variables"] = variables
            
        response = requests.post(self.API_URL, json=payload, headers=self.headers, timeout=15)
        response.raise_for_status()
        res_json = response.json()
        
        if "errors" in res_json:
            raise RuntimeError(f"Monday API Error: {res_json['errors']}")
        return res_json.get("data", {})

    def fetch_board_data(self, board_id: str) -> pd.DataFrame:
        """Fetch items, column values, and metadata for a specific board."""
        query = """
        query GetBoardData($boardId: [ID!]) {
          boards(ids: $boardId) {
            id
            name
            columns {
              id
              title
              type
            }
            items_page(limit: 500) {
              items {
                id
                name
                group {
                  title
                }
                column_values {
                  id
                  text
                  value
                }
              }
            }
          }
        }
        """
        data = self._execute_query(query, {"boardId": [board_id]})
        boards = data.get("boards", [])
        if not boards:
            raise ValueError(f"No board found with ID: {board_id}")
            
        board = boards[0]
        col_id_to_title = {col['id']: col['title'] for col in board['columns']}
        
        rows = []
        for item in board['items_page']['items']:
            row = {
                "Item ID": item["id"],
                "Item Name": item["name"],
                "Group": item.get("group", {}).get("title", "Default")
            }
            for cv in item["column_values"]:
                col_name = col_id_to_title.get(cv["id"], cv["id"])
                row[col_name] = cv.get("text", None)
            rows.append(row)
            
        return pd.DataFrame(rows)