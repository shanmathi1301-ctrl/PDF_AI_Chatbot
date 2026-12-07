from pdf_processor import extract_text_from_pdf, chunk_text

with open("sample.pdf", "rb") as pdf_file:
    text = extract_text_from_pdf(pdf_file)

chunks = chunk_text(text)

print("Total chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}:")
    print(chunk)