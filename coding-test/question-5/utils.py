import anthropic
import base64
import sqlite3
from schema import Receipt

import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("API_KEY")


client = anthropic.Anthropic(api_key=api_key)

def process_file(uploaded_file):
    image_bytes = uploaded_file.read()
    image_base64 = base64.b64encode(image_bytes).decode('utf-8')
    media_type = uploaded_file.type 

    
    response = client.messages.parse(
        model="claude-haiku-4-5", 
        max_tokens=1000,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": media_type,
                            "data": image_base64,
                        },
                    },
                    {
                        "type": "text",
                        "text": """
                        Analyze this receipt. Note the price/amount on the items. Sometime, the receipt only contain amount or price, calculate with the qty information to determine which one is which. 
                        The amount must be the result of price times qty. The qty is the ground truth. Return according to the output config
                        """
                    }
                ],
            }
        ],
        output_format=Receipt)
    
    receipt = response.parsed_output
    return receipt



def run_sqlite_query(query: str):
    try:
        conn = sqlite3.connect("receipts.db")
        cursor = conn.cursor()
        cursor.execute(query)
        results = cursor.fetchall()
        column_names = [description[0] for description in cursor.description]
        conn.close()

        return [dict(zip(column_names, row)) for row in results]
    except Exception as e:
        return f"Error executing query: {e}"
    

tools = [
    {
        "name": "run_sqlite_query",
        "description": """
        Run a SQL query on the receipts database. Use like when searching a name from the database
        Tables:
        - receipts (id, store_name, date, subtotal, tax, total)
        - items (id, receipt_id, item_name, price, quantity, amount)
        The 'date' column is in YYYY-MM-DD format.
        Use this tool to answer questions about spending, specific items, or merchant history.
        """,
        "input_schema": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "The SQL query to run. Example: SELECT SUM(total) FROM receipts WHERE date = '2024-06-20'"
                }
            },
            "required": ["query"]
        }
    }
]