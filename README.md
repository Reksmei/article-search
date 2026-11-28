# Article Semantic Search 🔍

A semantic search and recommendation engine that matches natural language queries to relevant articles using vector embeddings and cosine distance in Python.

---

## 📌 Overview

This project provides an interactive semantic search tool for querying a curated database of news and editorial articles (`articles.json`). Instead of relying on rigid keyword matching, it leverages dense text embeddings to capture contextual and semantic intent, evaluates vector similarity using cosine distance, and provides an interactive terminal CLI to recommend top matching articles in real time.

---

## 🚀 Key Features

* **Data Pipeline & Formatting**: Parses article metadata (headlines, topics, keywords) and synthesizes rich, contextual string representations for embedding generation.
* **Semantic Vector Embeddings**: Uses sentence transformer models to map both article documents and search queries into high-dimensional vector spaces.
* **Similarity & Ranking Engine**: Computes pairwise vector similarity using **Cosine Distance** ($1 - \text{cosine\_similarity}$) from `scipy.spatial.distance` to retrieve the top $N$ closest semantic matches.
* **Interactive CLI**: Terminal interface allowing continuous search queries with input validation, formatted recommendations, and graceful exit controls.

---

## 📂 Project Structure

```text
.
├── articles.json          # Dataset with headline, topic, and keyword metadata
├── embedding.py           # Document text formatting and sentence embedding generation
├── semantic_search.py     # Cosine distance calculation and top-N ranking algorithms
├── main.py                # Interactive CLI application for running real-time searches
├── requirements.txt       # Python package dependencies
├── .env                   # Environment configuration (e.g., Hugging Face access token)
├── .gitignore             # Git ignore rules for environment files and artifacts
└── README.md              # Project documentation
```

---

## 🛠️ Technologies Used

* **Python 3**
* **sentence-transformers**
* **scipy**
* **numpy**
* **python-dotenv**

---

## ⚙️ Getting Started

### 1. Prerequisites & Installation

Ensure you have Python 3.10+ installed. Install the required dependencies:

```bash
pip install -r requirements.txt
```

### 2. Environment Configuration

Create a `.env` file in the project root to configure your Hugging Face credentials (if required by your chosen model):

```env
HF_TOKEN=your_huggingface_token_here
```

### 3. Running the Application

Launch the semantic search CLI by running `main.py`:

```bash
python3 main.py
```

> **Note**: Running `main.py` loads `articles.json` and pre-computes document embeddings upon startup before opening the interactive query prompt.

---

## 📊 Pipeline Workflow

1. **`embedding.py`**:
   - Reads `articles.json` containing article metadata.
   - Converts each article into an enriched text representation (`create_article_text`) by combining headline, topic, and keywords.
   - Encodes all articles into dense embedding vectors (`embed_articles`).
   - Exposes `embed_query` to transform live user queries into embedding vectors.
2. **`semantic_search.py`**:
   - Computes cosine distances between the query vector and all stored article embeddings (`find_n_closest`).
   - Sorts matches by distance in ascending order to identify the most semantically relevant candidates.
   - Extracts and returns the headlines of the top $N$ recommended articles (`recommend_articles`).
3. **`main.py`**:
   - Imports article records, pre-computed document embeddings, and the recommendation functions.
   - Starts an interactive terminal loop prompting the user for search queries.
   - Generates the query vector and displays the top matching headlines.
   - Accepts `'quit'`, `'exit'`, or `'q'` to gracefully terminate the CLI.
