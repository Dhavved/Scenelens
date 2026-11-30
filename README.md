# SceneLens 📖

**An AI-powered application for reconstructing and visualising literary scenes using Retrieval-Augmented Generation (RAG).**

## Overview

SceneLens explores how Large Language Models (LLMs) and Retrieval-Augmented Generation can help readers visualise scenes from literary works.

When reading a novel, understanding a particular scene may require information scattered across different chapters. SceneLens addresses this by retrieving relevant passages from an indexed book and combining them with a reader-selected passage to generate a structured interpretation of the scene.

The reconstructed scene is then used to create a prompt for AI image generation.

## How It Works

SceneLens follows a retrieval-augmented generation pipeline:

1. **PDF ingestion:** Extracts text from an uploaded book using PyPDFLoader.
2. **Text chunking:** Splits extracted text into smaller, overlapping chunks.
3. **Metadata enrichment:** Adds book titles, chunk positions, page numbers and neighbouring chunk references.
4. **Embedding generation:** Converts text chunks into vector embeddings using Ollama.
5. **Vector storage:** Stores embeddings and text chunks in ChromaDB.
6. **Context retrieval:** Retrieves relevant chunks based on semantic similarity to the selected passage.
7. **Scene reconstruction:** Combines the selected passage and retrieved context to generate a structured scene specification using an LLM.
8. **Image generation:** Converts the structured scene into a visual prompt for image generation.

## Architecture

```text
              PDF BOOK
                  |
                  v
            PDF Extraction
                  |
                  v
             Text Chunking
                  |
                  v
          Metadata Enrichment
                  |
                  v
          Embedding Generation
                  |
                  v
              ChromaDB
                  |
                  |
        SELECTED PASSAGE
                  |
                  v
          Semantic Retrieval
                  |
                  v
          Retrieved Context
                  |
                  v
          LLM Scene Reconstruction
                  |
                  v
         Structured Scene Output
                  |
                  v
          Image Prompt Generation
                  |
                  v
           Image Generation
```

## Technology Stack

| Component            | Technology                     |
| -------------------- | ------------------------------ |
| Programming language | Python                         |
| LLM orchestration    | LangChain                      |
| Language model       | Qwen3 via Ollama               |
| Embedding model      | nomic-embed-text via Ollama    |
| Vector database      | ChromaDB                       |
| Structured output    | Pydantic                       |
| PDF processing       | PyPDFLoader                    |
| Text splitting       | RecursiveCharacterTextSplitter |
| Image generation     | Cloudflare Workers AI          |
| Image model          | FLUX.1 Schnell                 |

## Getting Started

### Prerequisites

- Python 3.12 or a compatible version.
- [Ollama](https://ollama.com/) installed and running.
- Cloudflare Workers AI credentials.

### 1. Clone the repository

```bash
git clone https://github.com/Dhavved/Scenelens.git

cd Scenelens
```

### 2. Install dependencies

Using `uv`:

```bash
uv sync
```

### 3. Download the required Ollama models

```bash
ollama pull qwen3:8b
ollama pull nomic-embed-text
```

Ensure Ollama is running locally.

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=qwen3:8b
EMBEDDING_MODEL=nomic-embed-text

CLOUDFLARE_ACCOUNT_ID=your_account_id
CLOUDFLARE_API_TOKEN=your_api_token
IMAGE_MODEL=@cf/black-forest-labs/flux-1-schnell
```

Replace the placeholders with your actual credentials. Never commit your `.env` file to GitHub.

## Running SceneLens

SceneLens currently has two program entry points.

### 1. Ingest a book

Place PDF files in the configured books directory, then run:

```bash
uv run python -m scenelens.pipeline
```

The ingestion pipeline extracts, chunks, embeds and stores the book contents in ChromaDB.

### 2. Visualise a passage

Run the CLI:

```bash
uv run python -m scenelens.cli
```

Choose the visualisation option and paste the passage you want to reconstruct.

SceneLens retrieves relevant context and generates a structured scene interpretation and image prompt.

## Project Structure

```text
Scenelens/
│
├── scenelens/
│   ├── __init__.py
│   ├── config.py
│   ├── ingestion.py
│   ├── pipeline.py
│   ├── retriever.py
│   ├── scene_reconstructor.py
│   ├── image_generator.py
│   └── cli.py
│
├── data/
│   ├── books/
│   ├── vector_store/
│   ├── generated_images/
│   └── generated_prompts/
│
├── .env
├── .gitignore
├── pyproject.toml
└── README.md
```

## Current Limitations

- The application currently supports PDF books.
- Retrieval is based on semantic similarity and may return irrelevant or incomplete context.
- Scene reconstruction may omit details or introduce inaccurate interpretations.
- Generated images may not fully reflect the original literary descriptions.
- Image generation and LLM inference introduce additional processing time.

## Future Improvements

Future development will focus on improving the reliability and performance of SceneLens.

Planned improvements include:

- **Retrieval evaluation:** Assessing the relevance of retrieved chunks using metrics such as Precision\@3.
- **RAG effectiveness:** Comparing scene reconstruction with and without retrieved context to determine whether retrieval improves accuracy.
- **Visual fidelity evaluation:** Assessing how accurately generated images represent characters, settings, objects and actions described in the source passages.
- **Performance optimisation:** Measuring and reducing ingestion, retrieval, reconstruction and image-generation latency.
- **Improved retrieval:** Exploring ways to improve contextual coverage and retrieval relevance.
- **Application interface:** Developing a user-friendly interface for book uploads and passage visualisation.

## Author

Developed by [Dhavved](https://github.com/Dhavved).

SceneLens is a personal AI engineering project exploring the application of Large Language Models, semantic retrieval and generative AI to literary interpretation and visualisation.
