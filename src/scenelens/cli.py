from pathlib import Path
from time import perf_counter
from .ingestion import Ingestor
from .retriever import retrieve_context, format_context
from .image_generator import generate_image
from .config import (CHROMA_DIR, 
                     EMBEDDING_MODEL, 
                     OLLAMA_BASE_URL, 
                     )
from .scene_reconstructor import reconstruct_scene, build_image_prompt


def main():
    # Users enter input
    print("\n=== Welcome to SceneLens ===\n")
    print("1. Add a new book path")
    print("2. Visualise a passage")

    choice = input("Select an option: ")

    if choice == "1":
        # Initialise Ingestor with the necessary parameters
        ingestor = Ingestor(
            chroma_dir=CHROMA_DIR,
            embedding_model=EMBEDDING_MODEL,
            ollama_base_url=OLLAMA_BASE_URL
        )

        pdf = input("Paste the pdf path here: ")
        ingestor.ingest_book(Path(pdf))

    elif choice == "2":
        # Run Scenelens app
        highlight = input("\nPaste your highlighted passage: ")

        ## retrieve the relevant contexts
        start = perf_counter()
        print("Retrieving relevant documents...")
        documents = retrieve_context(highlight)
        formatted_context = format_context(documents) #outputs just the content of the retrieved documents
        print(formatted_context)
        
        retrieval_time = perf_counter() - start
    
        ## reconstruct the scene & build prompt
        start = perf_counter()
        print("Starting scene reconstruction...")

        scene = reconstruct_scene(highlight, formatted_context)
        print(scene)
        prompt = build_image_prompt(scene)
        print(prompt)

        
        llm_time = perf_counter() - start

        print("Scene reconstruction completed")

        ## pass off prompt to image generator
        start = perf_counter()
        print("Starting image generation...")

        generate_image(prompt)

        image_time = perf_counter() - start


        # Performance report
        print("\n=== PERFORMANCE REPORT ===")
        print(f"Retrieval: {retrieval_time:.2f} seconds")
        print(f"Scene reconstruction: {llm_time:.2f} seconds")
        print(f"Image generation: {image_time:.2f} seconds")

        print(
            f"Total time: "
            f"{retrieval_time + llm_time + image_time:.2f} seconds"
        )

        print("Image saved in the images folder")

    else:
        print("Invalid input")



if __name__ == "__main__": 
    main()
