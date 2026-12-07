from pdf_processor import (
    extract_text_from_pdf,
    chunk_text,
    generate_embeddings,
    create_vector_store,
    store_chunks,
    search_chunks,
    generate_answer
)

# 1. Extract PDF text
with open("sample.pdf", "rb") as pdf_file:
    text = extract_text_from_pdf(pdf_file)

# 2. Create chunks
chunks = chunk_text(text)

# 3. Generate embeddings
embeddings = generate_embeddings(chunks)

# 4. Store chunks in ChromaDB
collection = create_vector_store()
store_chunks(collection, chunks, embeddings)

# 5. Ask a question
question = input("Ask a question about your PDF: ")

# 6. Generate question embedding
question_embedding = generate_embeddings([question])[0]

# 7. Retrieve relevant chunks
relevant_chunks = search_chunks(
    collection,
    question,
    question_embedding
)

# 8. Generate answer
answer = generate_answer(question, relevant_chunks)

print("\nAI Answer:")
print(answer)