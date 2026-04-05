

import duckdb

from collectors.reddit import fetch_reddit_posts
from processing.keyword_extractor import extract_tool_mentions
from storage.database import get_connection, initialize


def save_posts(posts, conn: duckdb.DuckDBPyConnection):
    
    for post in posts:
        conn.execute("""
            INSERT INTO raw_posts VALUES (?, ?, ?, ?, ?, ?, ?, ?)             
        """, (
            post["id"]
            ,post["source"]
            ,post["title"]
            ,post["content"]
            ,post["author"]
            ,post["score"]
            ,post["created_at"]
            ,post["collected_at"]
        ))
        
def process_posts(conn: duckdb.DuckDBPyConnection):
    posts = conn.execute("""
        SELECT id, title, content
        FROM raw_posts                     
    """).fetchall()
    
    for post_id, title, content in posts:
        full_text = f"{title}_{content}"
        mentions = extract_tool_mentions(full_text)
        
        for tool, count in mentions.items():
            conn.execute("""
                INSERT INTO tool_mentions VALUES (?, ?, ?)             
            """, (post_id, tool, count))
    
    
if __name__ == "__main__":
    
    try:
        conn = get_connection()
        initialize(conn)
        
        posts = fetch_reddit_posts()
        save_posts(posts, conn)
        print(f"Saved {len(posts)} posts.")
        
        process_posts(conn)
    finally:
        conn.close()