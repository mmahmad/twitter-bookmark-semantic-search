# Twitter Bookmarks Semantic Search

Search your Twitter/X bookmarks using semantic similarity. Find relevant tweets even when they don't contain your exact search terms.

## Overview

This tool lets you semantically search through your Twitter bookmarks by:
1. Converting bookmarks to embeddings using OpenAI's API
2. Building a fast vector search index with FAISS
3. Finding tweets by meaning, not just keywords

## Prerequisites

- Python 3.8+
- [uv](https://github.com/astral-sh/uv) package manager
- OpenAI API key
- Twitter/X bookmarks exported using [Twillot](https://twillot.com/)

## Getting Started

### 1. Export Your Bookmarks

Use [Twillot](https://twillot.com/) to export your Twitter/X bookmarks as a markdown file. Place the exported file in this directory and name it (or update the filename in the scripts).

### 2. Set Up Your API Key

Create a `.env` file in the project directory:
```bash
cp .env.example .env
```

Then edit `.env` and add your OpenAI API key:
```
OPENAI_API_KEY=your-api-key-here
```

### 3. Install Dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Build the Search Index

```bash
uv run build_index.py
```

This will:
- Parse your bookmarks file
- Generate embeddings for all tweets (takes a few minutes)
- Create a FAISS index for fast searching
- Save everything to disk

## Usage

### Basic Search

```bash
uv run search.py "your search query" [number_of_results]
```

### Examples

```bash
# Find tweets about AI research
uv run search.py "artificial intelligence papers" 5

# Find startup advice
uv run search.py "startup growth strategies" 10

# Find coding tips
uv run search.py "programming best practices"

# Find career guidance
uv run search.py "software engineering career advice" 8
```

### Search Results

Results include:
- Similarity score
- Tweet date and type (post/reply/quote)
- Engagement metrics (likes, bookmarks)
- Tweet text preview
- Direct link to the original tweet

## How It Works

1. **Parsing**: Extracts tweets from the Twillot markdown export
2. **Embedding**: Uses OpenAI's `text-embedding-3-small` model to convert tweets into 1536-dimensional vectors
3. **Indexing**: Builds a FAISS index for fast cosine similarity search
4. **Searching**: Converts your query to an embedding and finds the most similar tweets

## Files Generated

- `tweets.index` - FAISS vector index
- `tweets_data.pkl` - Pickled tweet metadata

## Tips

- Use natural language queries ("how to learn machine learning")
- Be specific about what you're looking for
- Try different phrasings if results aren't relevant
- Semantic search finds meaning, not just keywords

## Tech Stack

- **OpenAI Embeddings**: High-quality text embeddings
- **FAISS**: Fast similarity search from Meta AI
- **Python**: Data processing and search logic
