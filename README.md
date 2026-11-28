# SceneLens

SceneLens is a RAG-powered literary scene reconstruction prototype.

The idea is simple:

> A reader highlights a passage from a book or pastes the highlight in the cli. SceneLens retrieves relevant context from elsewhere in the book, asks a local LLM to reconstruct the scene as structured visual information, and generates an image that stays faithful to the book, not just one that's random.

## Architecture

PDF
→ PyPDFLoader
→ RecursiveCharacterTextSplitter
→ Ollama embeddings
→ ChromaDB
→ semantic retrieval
→ Qwen via Ollama
→ structured scene specification
→ image prompt
→ image generator

The important RAG experiment is that the highlighted passage is **not** used alone. SceneLens retrieves surrounding and semantically related passages so the generated scene can remain grounded in the source text.

## Requirements

- Python 3.11+
- Ollama
- A local Qwen model, e.g. `qwen3:8b`
- An Ollama embedding model, e.g. `nomic-embed-text`

Install Ollama models:

```bash
ollama pull qwen3:8b
ollama pull nomic-embed-text
```

Install Python dependencies:

```bash
uv sync
```

Or with pip:

```bash
pip install -r requirements.txt
```

## Project structure

```text
scenelens/
├── app/
│   ├── config.py
│   ├── ingestion.py
│   ├── metadata.py
│   ├── retriever.py
│   ├── scene_reconstruction.py
│   ├── image_generator.py
│   ├── cli.py
|   └── pipeline.py
├── data/
│   ├── books/
│   └── vector_store/
├── tests/
├── .env.example
├── requirements.txt
├── pyproject.toml
└── README.md
```

