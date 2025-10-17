import pickle
import numpy as np
from openai import OpenAI
import faiss
from parse_tweets import parse_tweets
import time
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

print("Loading tweets...")
all_posts = parse_tweets('all_tweets_2025-10-16_21_49_06.md')
print(f"Found {len(all_posts)} posts")

print("\nFiltering posts with valid text...")
posts = [post for post in all_posts if post['text'].strip()]
print(f"Found {len(posts)} posts with text")

print("\nGenerating OpenAI embeddings (this may take a few minutes)...")
texts = [post['text'].strip() for post in posts]

embeddings = []
batch_size = 100

for i in range(0, len(texts), batch_size):
    batch = texts[i:i+batch_size]
    print(f"Processing batch {i//batch_size + 1}/{(len(texts) + batch_size - 1)//batch_size}...")
    
    response = client.embeddings.create(
        input=batch,
        model="text-embedding-3-small"
    )
    
    batch_embeddings = [item.embedding for item in response.data]
    embeddings.extend(batch_embeddings)
    
    time.sleep(0.1)

embeddings = np.array(embeddings, dtype='float32')

print("\nBuilding FAISS index...")
dimension = embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)

faiss.normalize_L2(embeddings)
index.add(embeddings)

print("\nSaving index and data...")
faiss.write_index(index, 'tweets.index')
with open('tweets_data.pkl', 'wb') as f:
    pickle.dump(posts, f)

print(f"\n✓ Done! Indexed {len(posts)} tweets")
print(f"Index file: tweets.index")
print(f"Data file: tweets_data.pkl")
