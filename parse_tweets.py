import re
import json
from typing import List, Dict

def parse_tweets(file_path: str) -> List[Dict]:
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    posts = []
    post_pattern = r'## Post \d+\s+```yaml\s+(.*?)\s+```\s+(.*?)(?=## Post \d+|$)'
    
    matches = re.finditer(post_pattern, content, re.DOTALL)
    
    for match in matches:
        metadata_str = match.group(1)
        text = match.group(2).strip()
        
        metadata = {}
        for line in metadata_str.split('\n'):
            if ':' in line:
                key, value = line.split(':', 1)
                key = key.strip().strip('"')
                value = value.strip().strip('"')
                metadata[key] = value
        
        posts.append({
            'source': metadata.get('Source', ''),
            'created_at': metadata.get('Created At', ''),
            'post_type': metadata.get('Post Type', ''),
            'text': text,
            'views': metadata.get('Views', ''),
            'bookmarks': metadata.get('Bookmarks', ''),
            'likes': metadata.get('Likes', '')
        })
    
    return posts

if __name__ == '__main__':
    posts = parse_tweets('all_tweets_2025-10-16_21_49_06.md')
    print(f"Parsed {len(posts)} posts")
    print(f"\nFirst post:\n{json.dumps(posts[0], indent=2)}")
