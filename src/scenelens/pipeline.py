from pathlib import Path
from .config import (
    BOOKS_DIR,
    CHROMA_DIR,
    EMBEDDING_MODEL,
    OLLAMA_BASE_URL,
)
from .ingestion import Ingestor

def main():
    # This function is the entry point for the ingestion process. It initializes the Ingestor class with the necessary parameters
    # and processes all PDF files in the specified directory.

    ingestor = Ingestor(
        chroma_dir=CHROMA_DIR,
        embedding_model=EMBEDDING_MODEL,
        ollama_base_url=OLLAMA_BASE_URL
    )
    
    #pdf_files = list(BOOKS_DIR.rglob("**/*.pdf")) searches recursively for all documents in Book directory with the .pdf extension
    #if not pdf_files:
        #print(f"No PDF files found in {BOOKS_DIR}.")
        #return
    
    #Since we're testing with a single book
    pdf = BOOKS_DIR.glob("*.pdf")
    if pdf:
        ingestor.ingest_book(pdf)
    else:
        print(f"No PDF file found in {BOOKS_DIR}.")

if __name__ == "__main__":
    main()
