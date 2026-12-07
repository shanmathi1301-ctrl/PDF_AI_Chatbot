from pdf_processor import (
    extract_text_from_pdf,
    chunk_text,
    generate_embeddings,
    create_vector_store,
    store_chunks
)

with open("sample.pdf", "rb") as pdf_file:
    text = extract_text_from_pdf(pdf_file)

chunks = chunk_text(text)

embeddings = generate_embeddings(chunks)

collection = create_vector_store()

store_chunks(collection, chunks, embeddings)

print("Total stored documents:", collection.count())