

import re
from collections import Counter


TOOLS = [
    "duckdb"
    ,"dbt"
    ,"airflow"
    ,"dagster"
    ,"snowflake"
    ,"bigquery"
    ,"databricks"
    ,"spark"
    ,"kafka"
    ,"airbyte"
    ,"fivetran"
    ,"delta lake"
    ,"lakehouse"
    ,"data quality"
]

def extract_tool_mentions(text: str):
    text_lower = text.lower()
    counts = Counter()
    
    for tool in TOOLS:
        pattern = r"\b" + re.escape(tool) + r"\b"
        matches = re.findall(pattern, text_lower)
        if matches:
            counts[tool] += len(matches)
            
        
    return counts