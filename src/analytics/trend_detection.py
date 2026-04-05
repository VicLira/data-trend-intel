
import duckdb


def compute_trends(conn: duckdb.DuckDBPyConnection):
    result = conn.execute("""
        WITH last_7 AS (
            SELECT tool, SUM(mention_count) AS mentions
            FROM tool_mentions tm
            JOIN raw_posts rp 
                ON tm.post_id = rp.id
            WHERE rp.created_at >= CURRENT_DATE - INTERVAL 7 DAY
            GROUP BY tool
        ),
        previous_7 AS (
            SELECT tool, SUM(mention_count) AS mentions
            FROM tool_mentions tm
            JOIN raw_posts rp ON tm.post_id = rp.id
            WHERE rp.created_at BETWEEN
                CURRENT_DATE - INTERVAL 14 DAY
                AND CURRENT_DATE - INTERVAL 7 DAY
            GROUP BY tool
        )      
        SELECT
            l.tool
            ,l.mentions AS last_7_days
            ,COALESCE(p.mentions, 0) AS previous_7_days
            ,CASE
                WHEN COALESCE(p.mentions, 0) = 0 THEN 100
                ELSE ROUND(
                    (l.mentions - p.mentions) * 100.0 / p.mentions, 2
                )
            END as growth_percent
        FROM last_7 l
        LEFT JOIN previous_7 p 
            ON l.tool = p.tool
        ORDER BY growth_percent DESC
    """).fetchall()
    
    classified = []
    
    for tool, last7, prev7, growth in result:
        if prev7 == 0 and last7 >= 5:
            status = "EMERGENTE"
        elif growth > 40:
            status = "EM ALTA"
        elif growth < -30:
            status = "EM QUEDA"
        else:
            status = "ESTÁVEL"
            
        classified.append({
            "tool": tool
            ,"last_7": last7
            ,"previous_7": prev7
            ,"growth": growth
            ,"status": status
        })
    
    return classified