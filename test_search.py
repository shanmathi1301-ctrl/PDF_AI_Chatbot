from pdf_processor import (
    extract_text_from_pdf,
    chunk_text,
    generate_embeddings,
    create_vector_store,
    store_chunks,
    search_chunks
)

# Extract PDF text
with open("sample.pdf", "rb") as pdf_file:
    text = extract_text_from_pdf(pdf_file)

# Create chunks and embeddings
chunks = chunk_text(text)
embeddings = generate_embeddings(chunks)

# Store chunks in ChromaDB
collection = create_vector_store()
store_chunks(collection, chunks, embeddings)

# Ask a question
question = "What is the main topic of this document?"

# Generate embedding for the question
question_embedding = generate_embeddings([question])[0]

# Retrieve relevant chunks
results = search_chunks(
    collection,
    question,
    question_embedding
)

print("\nRelevant information:")
for result in results:
    print(result)