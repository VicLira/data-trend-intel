CREATE TABLE IF NOT EXISTS raw_posts (
    id TEXT
    ,source TEXT
    ,title TEXT
    ,content TEXT
    ,author TEXT
    ,score INTEGER  
    ,create_at TIMESTAMP
    ,collected_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS tool_mentions (
    post_id TEXT
    ,tool TEXT
    ,mention_count INTEGER
);