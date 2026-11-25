from pathlib import Path
from .config import (
    BOOKS_DIR,
    CHROMA_DIR,
    EMBEDDING_MODEL,
    OLLAMA_BASE_URL,
)
from .ingestion import Ingestor

def main():
    # This function is the entry point for the ingestion process. It initializes the Ingestor class and processes all PDF files in the specified directory.
    
    pdf_files = list(BOOKS_DIR.rglob("**/*.pdf"))
    if not pdf_files:
        print(f"No PDF files found in {BOOKS_DIR}.")
        return

    #Initialise Ingestor with the necessary parameters
    ingestor = Ingestor(
        chroma_dir=CHROMA_DIR,
        embedding_model=EMBEDDING_MODEL,
        ollama_base_url=OLLAMA_BASE_URL
    )

    for pdf in pdf_files:
        ingestor.ingest_book(pdf)

if __name__ == "__main__":
    main()
