from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

from .config import CHROMA_DIR, EMBEDDING_MODEL, OLLAMA_BASE_URL

def get_vectorstore():
    embeddings = OllamaEmbeddings(
        model=EMBEDDING_MODEL,
        base_url=OLLAMA_BASE_URL,
    )

    return Chroma(
        collection_name="Scenelens",
        embedding_function=embeddings,
        persist_directory=str(CHROMA_DIR),
    )

def retrieve_context(query: str, k: int = 6): 
    vector_store = get_vectorstore()
    documents = vector_store.similarity_search(query, k=k)
    print(f"Retrieved {len(documents)} relevant chunks")
    return documents
    

def format_context(documents):
    contexts = []

    for doc in documents:
        contexts.append(doc.page_content)

    return "\n\n".join(contexts)