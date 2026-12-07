
# PDF AI Chatbot

## Project Overview
A Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions about their content.

## Features
- Upload PDF documents
- Extract text from PDFs
- Split text into smaller chunks
- Generate embeddings using Gemini
- Store and retrieve vectors using ChromaDB
- Retrieve relevant information using semantic search
- Generate context-based answers using Gemini AI
- Interactive Streamlit interface

## Technologies Used
- Python
- Streamlit
- Google Gemini API
- ChromaDB
- PyMuPDF
- Python-dotenv

## How to Run

1. Clone this repository.
2. Install dependencies:

   pip install -r requirements.txt

3. Create a `.env` file and add your Gemini API key:

   GEMINI_API_KEY=your_api_key_here

4. Run the application:

   streamlit run app.py

## Project Type
Generative AI | Retrieval-Augmented Generation (RAG)
