import fitz
import chromadb
import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    import streamlit as st
    api_key = st.secrets.get("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)


def extract_text_from_pdf(pdf_file):
    document = fitz.open(stream=pdf_file.read(), filetype="pdf")

    extracted_text = ""

    for page in document:
        extracted_text += page.get_text()

    document.close()

    return extracted_text


def chunk_text(text, chunk_size=500, overlap=50):
    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size

        chunk = text[start:end]

        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks
def create_vector_store():
    client = chromadb.PersistentClient(
        path="./chroma_db"
    )

    collection = client.get_or_create_collection(
        name="pdf_documents"
    )

    return collection
def store_chunks(collection, chunks, embeddings):
    collection.upsert(
        ids=[str(i) for i in range(len(chunks))],
        documents=chunks,
        embeddings=embeddings
    )

    print("Document chunks stored successfully!")
def generate_embeddings(chunks):
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=chunks
    )

    embeddings = []
    for embedding in response.embeddings:
        embeddings.append(embedding.values)

    return embeddings
def search_chunks(collection, query, query_embedding, n_results=3):
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )

    return results["documents"][0]
def generate_answer(question, relevant_chunks):
    context = "\n\n".join(relevant_chunks)

    prompt = f"""
    You are a helpful PDF assistant.

    Answer the question using only the context below.

    Context:
    {context}

    Question:
    {question}

    If the answer is not available in the context,
    clearly say that the PDF does not contain this information.
    """

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    return response.texts
