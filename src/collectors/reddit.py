import requests
from datetime import datetime

SUBREDDITS = ["dataengineering", "analytics", "bigdata"]

def fetch_reddit_posts(limit=100):
    posts = []
    
    headers = {"User-Agent": "trend-intel-agent"}
    
    for sub in SUBREDDITS:
        url = f"https://www.reddit.com/r/{sub}/new.json?limit={limit}"
        response = requests.get(url, headers=headers)
        
        if response.status_code != 200:
            continue
        
        data = response.json()
        
        for item in data["data"]["children"]:
            post = item["data"]
            
            posts.append({
                "id": post["id"]
                ,"source": f"reddit_{sub}"
                ,"title": post["title"]
                ,"content": post.get("selftext", "")
                ,"author": post.get("author")
                ,"score": post.get("score", 0)
                ,"created_at": datetime.fromtimestamp(post["created_utc"])
                ,"collected_at": datetime.now()
            })
            
    return posts