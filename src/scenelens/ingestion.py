from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter 
import uuid


#Create a class to handle the ingestion of PDF documents from loading to storing them in a vector store.
class Ingestor:

    # This class handles the ingestion of PDF documents into a vector store. It loads the PDF, splits it into chunks, enriches the metadata, generates embeddings, and stores them in ChromaDB.

    def __init__(self,chroma_dir: Path, embedding_model: str, ollama_base_url: str):
        self.embedding_model = OllamaEmbeddings(
            model = embedding_model, 
            base_url = ollama_base_url)

        self.vector_store = Chroma(
            collection_name="Scenelens",
            embedding_function=self.embedding_model,
            persist_directory=str(chroma_dir),  # Where to save data locally
        )

        self.splitter = RecursiveCharacterTextSplitter(
                chunk_size=1000,
                chunk_overlap=200,
                separators=[
                    "\n\n",
                    "\n",
                    ". ",
                    " ",
                    "",
                ],
            )
        
    def load_pdf(self, pdf_path: Path):
        # Load all pages from a PDF file
        print(f"\nProcessing: {pdf_path.name}") # This is made possible by the pathlib library, which allows us to easily manipulate file paths and extract the file name from the full path.
        try:
            loader = PyPDFLoader(str(pdf_path))
            documents = loader.load()
            print(f"Loaded {len(documents)} pages from {pdf_path.name}")
            return documents
            
        except Exception as e:
            print(f"Error loading PDF {pdf_path.name}: {e}")


    def split_pdf(self, docs):
            # Split the PDF pages into smaller text chunks
            print(f"Splitting {len(docs)} documents into chunks...")
            chunks = self.splitter.split_documents(docs)
            if not chunks:
                raise RuntimeError(f"No text chunks created.")

            print(f"Split {len(docs)} documents into {len(chunks)} chunks.")
            return chunks

    def enrich_metadata(self, chunks, book_title: str):
        # Add lightweight metadata to every chunk
        enriched = []
        for index, chunk in enumerate(chunks):

            # Add book title to the metadata of each chunk
            chunk.metadata["book_title"] = book_title

            # Give each chunk a unique position in the book
            chunk.metadata["chunk_index"] = index

            #Keep track of the neighbouring chunks for context when searching
            if index > 0:
                chunk.metadata["previous_chunk"] = index - 1

            if index < len(chunks) - 1:
                chunk.metadata["next_chunk"] = index + 1

            #Since PyPDFLoader uses zero-based numbering for pages
            if "page" in chunk.metadata:
                chunk.metadata["page_number"] = (chunk.metadata["page"] + 1)
            enriched.append(chunk)

        return enriched

    def ingest_book(self, pdf_path: Path):
        documents = self.load_pdf(pdf_path)
        chunks = self.split_pdf(documents)
        enriched_chunks = self.enrich_metadata(chunks, pdf_path.stem)

        # add the documents to the vector store
        print(f"Adding {len(enriched_chunks)} chunks to the vector store...")
        self.vector_store.add_documents(enriched_chunks, ids = [str(uuid.uuid4()) for _ in range(len(enriched_chunks))])
        print(f"Successfully indexed {len(chunks)} chunks.")



        

    
