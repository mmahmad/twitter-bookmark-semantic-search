import sys
import pickle
import numpy as np
from openai import OpenAI
import faiss
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

def search_tweets(query: str, k: int = 10):
    print("Loading index...")
    index = faiss.read_index('tweets.index')
    
    with open('tweets_data.pkl', 'rb') as f:
        posts = pickle.load(f)
    
    print(f"Searching for: '{query}'\n")
    
    response = client.embeddings.create(
        input=[query],
        model="text-embedding-3-small"
    )
    query_embedding = np.array([response.data[0].embedding], dtype='float32')
    faiss.normalize_L2(query_embedding)
    
    distances, indices = index.search(query_embedding, k)
    
    for i, (idx, score) in enumerate(zip(indices[0], distances[0]), 1):
        post = posts[idx]
        print(f"--- Result {i} (score: {score:.3f}) ---")
        print(f"Date: {post['created_at']}")
        print(f"Type: {post['post_type']}")
        print(f"Likes: {post['likes']} | Bookmarks: {post['bookmarks']}")
        print(f"Text: {post['text'][:200]}{'...' if len(post['text']) > 200 else ''}")
        print(f"Link: {post['source']}")
        print()

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python search.py <query> [number_of_results]")
        print("Example: python search.py 'machine learning papers' 5")
        sys.exit(1)
    
    query = sys.argv[1]
    k = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    
    search_tweets(query, k)
