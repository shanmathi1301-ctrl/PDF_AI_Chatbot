from pdf_processor import (
    extract_text_from_pdf,
    chunk_text,
    generate_embeddings
)

with open("sample.pdf", "rb") as pdf_file:
    text = extract_text_from_pdf(pdf_file)

chunks = chunk_text(text)

embeddings = generate_embeddings(chunks)

print("Total chunks:", len(chunks))
print("Total embeddings:", len(embeddings))
print("First embedding:", embeddings[0][:5])