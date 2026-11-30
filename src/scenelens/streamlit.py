import streamlit as st
from pathlib import Path
from time import perf_counter

from .config import (
    BOOKS_DIR,
    CHROMA_DIR,
    EMBEDDING_MODEL,
    OLLAMA_BASE_URL,
)

from .ingestion import Ingestor
from .retriever import (
    get_vectorstore,
    retrieve_context,
    format_context,
)
from .scene_reconstructor import (
    reconstruct_scene,
    build_image_prompt,
)
from .image_generator import generate_image

# Set up page

st.set_page_config(page_title="SceneLens", page_icon="📖")

st.title("📖 SceneLens")
st.write("Bring literary scenes to life with AI.")


# Upload and process a book

st.header("Upload your book")

uploaded_file = st.file_uploader(
    "Choose a PDF book",
    type="pdf",
)

if uploaded_file and st.button("Process book"):

    try:
        BOOKS_DIR.mkdir(parents=True, exist_ok=True)

        pdf_path = BOOKS_DIR / uploaded_file.name
        pdf_path.write_bytes(uploaded_file.getvalue()) #Streamlit holds the uploaded PDF in memory, but your ingestion pipeline expects a file path on disk. The write_bytes() method writes binary data to pdf_path.

        with st.spinner("Processing your book..."):

            # Remove the previously indexed book (since this version works for a single upload per time)
            get_vectorstore().delete_collection()

            ingestor = Ingestor(
                chroma_dir=CHROMA_DIR,
                embedding_model=EMBEDDING_MODEL,
                ollama_base_url=OLLAMA_BASE_URL,
            )

            ingestor.ingest_book(pdf_path)

        st.session_state.book_name = uploaded_file.name #Stores the name of the uploaded book so it can be accessed during subsequent Streamlit reruns.
        st.success(f"{uploaded_file.name} successfully indexed.")

    except Exception as e:
        st.error(f"Book processing failed: {e}")


# Reconstruct a scene
if st.session_state.get("book_name"):

    st.divider()
    st.header("Visualise a passage")

    st.caption(f"Book: {st.session_state.book_name}")

    highlight = st.text_area(
        "Paste the passage you want to visualise",
        height=150,
    )

    if st.button("Generate scene", type="primary"):

        if not highlight.strip():
            st.warning("Please enter a passage.")

        else:
            try:
                with st.spinner("Reconstructing your scene..."):

                    # Retrieve relevant context
                    start = perf_counter()

                    documents = retrieve_context(highlight, k=3)

                    if not documents:
                        raise ValueError("No relevant context was retrieved.")

                    context = format_context(documents)
                    retrieval_time = perf_counter() - start

                    # Reconstruct the scene
                    start = perf_counter()

                    scene = reconstruct_scene(highlight, context)
                    prompt = build_image_prompt(scene)

                    reconstruction_time = perf_counter() - start

                    # Generate the image
                    start = perf_counter()

                    image_path = generate_image(prompt)

                    image_time = perf_counter() - start
                
                ## Display the reconstructed scene specification for the user.
                #st.subheader("Scene interpretation")
                #st.json(scene.model_dump())

                if image_path and Path(image_path).exists():
                    st.subheader("Generated image")
                    st.image(str(image_path), use_container_width=True)
                else:
                    st.warning("No image was generated.")

                st.subheader("Processing time")

                col1, col2, col3 = st.columns(3)

                col1.metric("Retrieval", f"{retrieval_time:.2f}s")
                col2.metric("Reconstruction", f"{reconstruction_time:.2f}s")
                col3.metric("Image generation", f"{image_time:.2f}s")

            except Exception as e:
                st.error(f"Scene generation failed: {e}")

else:
    st.info("Upload and process a book to get started.")
