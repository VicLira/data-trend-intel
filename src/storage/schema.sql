CREATE TABLE IF NOT EXISTS raw_posts (
    id TEXT PRIMARY KEY
    ,source TEXT
    ,title TEXT
    ,content TEXT
    ,author TEXT
    ,score INTEGER  
    ,created_at TIMESTAMP
    ,collected_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS tool_mentions (
    post_id TEXT
    ,tool TEXT
    ,mention_count INTEGER
    ,PRIMARY KEY (post_id, tool)
);

CREATE TABLE IF NOT EXISTS pain_mentions (
    post_id TEXT
    ,tool TEXT
    ,pain_detected BOOLEAN
)