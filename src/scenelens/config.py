import os
from pathlib import Path
from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parent.parent.parent #Gets the root directory
DATA_DIR = ROOT_DIR / "data"

load_dotenv(ROOT_DIR / ".env")

BOOKS_DIR = Path(os.getenv("BOOKS_DIR", DATA_DIR / "books"))
CHROMA_DIR = Path(os.getenv("CHROMA_DIR", DATA_DIR / "vector_store"))

PROMPTS_DIR = DATA_DIR / "generated_prompts"
IMAGES_DIR = DATA_DIR / "generated_images"


OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
LLM_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:8b")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "nomic-embed-text")

#IMAGE_MODEL = os.getenv("IMAGE_MODEL", "gemini-nano-banana-2.1")
#GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "") 

CLOUDFLARE_ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")
CLOUDFLARE_API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")
IMAGE_MODEL = os.getenv("IMAGE_MODEL", "@cf/black-forest-labs/flux-1-schnell")



