import streamlit as st

from pdf_processor import (
    extract_text_from_pdf,
    chunk_text,
    generate_embeddings,
    create_vector_store,
    store_chunks,
    search_chunks,
    generate_answer
)

st.set_page_config(
    page_title="PDF AI Chatbot",
    page_icon="📚"
)

st.title("📚 PDF AI Chatbot")
st.write("Upload a PDF and ask questions about its content.")
if "collection" not in st.session_state:
    st.session_state.collection = None

if "uploaded_filename" not in st.session_state:
    st.session_state.uploaded_filename = None
uploaded_file = st.file_uploader(
    "Upload your PDF document",
    type=["pdf"]
)
if uploaded_file is not None:

    if st.session_state.uploaded_filename != uploaded_file.name:

        st.success("PDF uploaded successfully!")
        st.write("File name:", uploaded_file.name)

        pdf_text = extract_text_from_pdf(uploaded_file)
        st.session_state.pdf_text = pdf_text

        chunks = chunk_text(pdf_text)
        st.write("Total text chunks:", len(chunks))

        embeddings = generate_embeddings(chunks)
        st.write("Total embeddings generated:", len(embeddings))

        collection = create_vector_store()

        store_chunks(collection, chunks, embeddings)

        st.session_state.collection = collection
        st.session_state.uploaded_filename = uploaded_file.name

        st.success("PDF data stored in ChromaDB successfully!")

    else:
        collection = st.session_state.collection

    st.subheader("Extracted PDF Text")
    st.text_area(
    "PDF Content",
    st.session_state.pdf_text,
    height=300
)
question = st.text_input(
    "Ask a question about your PDF:"
)
if question and st.session_state.collection is not None:

    question_embedding = generate_embeddings([question])[0]

    
    relevant_chunks = search_chunks(
        st.session_state.collection,
        question,
        question_embedding,
        n_results=3
    )


    st.subheader("Relevant PDF Information")

    for chunk in relevant_chunks:
        st.write(chunk)

    answer = generate_answer(
        question,
        relevant_chunks
    )

    st.subheader("AI Answer")
    st.write(answer)