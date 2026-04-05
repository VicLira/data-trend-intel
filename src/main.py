

import duckdb

from processing.pain_detector import detect_pain
from collectors.reddit import fetch_reddit_posts
from analytics.trend_detection import compute_trends
from storage.database import get_connection, initialize
from processing.keyword_extractor import extract_tool_mentions


def save_posts(posts, conn: duckdb.DuckDBPyConnection):
    
    for post in posts:
        conn.execute("""
            INSERT OR IGNORE INTO raw_posts VALUES (?, ?, ?, ?, ?, ?, ?, ?)             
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
        SELECT r.id, r.title, r.content
        FROM raw_posts r
        LEFT JOIN tool_mentions t
            ON r.id = t.post_id
        WHERE t.post_id IS NULL;           
    """).fetchall()
    
    for post_id, title, content in posts:
        full_text = f"{title}_{content}"
        mentions = extract_tool_mentions(full_text)
        pain = detect_pain(full_text)
        
        for tool, count in mentions.items():
            conn.execute("""
                INSERT OR IGNORE INTO tool_mentions VALUES (?, ?, ?)             
            """, (post_id, tool, count))
            
            conn.execute("""
                INSERT INTO pain_mentions VALUES (?, ?, ?)             
            """, (post_id, tool, pain))
    
    
if __name__ == "__main__":
    
    try:
        conn = get_connection()
        initialize(conn)
        
        posts = fetch_reddit_posts()
        save_posts(posts, conn)
        print(f"Saved {len(posts)} posts.")
        
        process_posts(conn)
        
        trends = compute_trends(conn)
        print("\n=== TRENDS ===")
        for t in trends:
            print(t)
    finally:
        conn.close()